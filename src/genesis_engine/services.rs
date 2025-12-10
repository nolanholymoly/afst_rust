// src/genesis_engine/services.rs

use std::collections::HashMap;
use std::sync::{Arc, RwLock};
use uuid::Uuid;

use crate::genesis_engine::errors::GenesisError;
use crate::genesis_engine::models::{
    Blueprint, BlueprintId, DecayComponentData, Entity, GrowthComponentData,
    StealableComponentData, TradableComponentData,
};

// --- Blueprint Repository ---

pub trait IBlueprintRepository {
    fn get_blueprint(&self, id: &BlueprintId) -> Result<Blueprint, GenesisError>;
    fn store_blueprint(&mut self, blueprint: Blueprint) -> Result<(), GenesisError>;
}

pub struct InMemoryBlueprintRepository {
    blueprints: HashMap<BlueprintId, Blueprint>,
}

impl Default for InMemoryBlueprintRepository {
    fn default() -> Self {
        Self::new()
    }
}

impl InMemoryBlueprintRepository {
    pub fn new() -> Self {
        Self {
            blueprints: HashMap::new(),
        }
    }
}

impl IBlueprintRepository for InMemoryBlueprintRepository {
    fn get_blueprint(&self, id: &BlueprintId) -> Result<Blueprint, GenesisError> {
        self.blueprints
            .get(id)
            .cloned()
            .ok_or_else(|| GenesisError::BlueprintNotFound(id.clone()))
    }

    fn store_blueprint(&mut self, blueprint: Blueprint) -> Result<(), GenesisError> {
        self.blueprints.insert(blueprint.id.clone(), blueprint);
        Ok(())
    }
}

// --- Entity Factory ---

pub struct EntityFactory {
    repository: Arc<RwLock<dyn IBlueprintRepository + Send + Sync>>,
}

impl EntityFactory {
    pub fn new(repository: Arc<RwLock<dyn IBlueprintRepository + Send + Sync>>) -> Self {
        Self { repository }
    }

    pub fn create_entity(&self, blueprint_id: &BlueprintId) -> Result<Entity, GenesisError> {
        let repo = self
            .repository
            .read()
            .map_err(|_| GenesisError::RepoLockFailed)?;
        let blueprint = repo.get_blueprint(blueprint_id)?;

        let entity_id = format!("{}_{}", blueprint.id, Uuid::new_v4().simple());
        let mut entity = Entity::new(entity_id, blueprint.id.clone(), blueprint.name.clone());

        for (comp_name, comp_data) in &blueprint.components_data {
            match comp_name.as_str() {
                "growth" => {
                    let data: GrowthComponentData = serde_json::from_value(comp_data.clone())
                        .map_err(GenesisError::ComponentDeserializationFailed)?;
                    entity.add_component(data);
                }
                "tradable" => {
                    let data: TradableComponentData = serde_json::from_value(comp_data.clone())
                        .map_err(GenesisError::ComponentDeserializationFailed)?;
                    entity.add_component(data);
                }
                "stealable" => {
                    let data: StealableComponentData = serde_json::from_value(comp_data.clone())
                        .map_err(GenesisError::ComponentDeserializationFailed)?;
                    entity.add_component(data);
                }
                "decay" => {
                    let data: DecayComponentData = serde_json::from_value(comp_data.clone())
                        .map_err(GenesisError::ComponentDeserializationFailed)?;
                    entity.add_component(data);
                }
                _ => {}
            }
        }

        Ok(entity)
    }
}

// --- Unit Tests ---

#[cfg(test)]
mod tests {
    use crate::genesis_engine::errors::GenesisError;
    use crate::genesis_engine::interfaces::Component;
    use crate::genesis_engine::models::{
        Blueprint, Entity, GrowthComponentData, TradableComponentData, Trait,
    };
    use crate::genesis_engine::services::{
        EntityFactory, IBlueprintRepository, InMemoryBlueprintRepository,
    }; // <-- CRITICAL FIX

    use serde_json::json;
    use std::collections::HashMap;
    use std::sync::{Arc, RwLock};

    #[test]
    fn test_entity_component_direct_add_get() {
        let mut entity = Entity::new(
            "test_id".to_string(),
            "bp_id".to_string(),
            "Test".to_string(),
        );
        let growth_comp = GrowthComponentData {
            current_stage: 1,
            total_stages: 5,
            growth_progress: 0.0,
        };

        entity.add_component(growth_comp);

        assert!(entity.has_component::<GrowthComponentData>());
        let retrieved = entity
            .get_component::<GrowthComponentData>()
            .expect("Component should exist");
        assert_eq!(retrieved.total_stages, 5);
    }

    #[test]
    fn test_create_entity_success() {
        let mut repo = InMemoryBlueprintRepository::new();
        let mut components_data = HashMap::new();
        components_data.insert(
            "growth".to_string(),
            json!({
                "current_stage": 1, "total_stages": 5, "growth_progress": 0.0
            }),
        );
        components_data.insert("tradable".to_string(), json!({ "base_value": 150 }));

        let blueprint = Blueprint {
            id: "test_blueprint".to_string(),
            name: "Test Item".to_string(),
            description: "".to_string(),
            immutable_traits: vec![Trait::Organic],
            components_data,
        };
        repo.store_blueprint(blueprint).unwrap();

        let factory = EntityFactory::new(Arc::new(RwLock::new(repo)));
        let entity = factory
            .create_entity(&"test_blueprint".to_string())
            .unwrap();

        assert_eq!(entity.name, "Test Item");
        assert!(entity.has_component::<GrowthComponentData>());
        assert!(entity.has_component::<TradableComponentData>());

        let growth = entity
            .get_component::<GrowthComponentData>()
            .expect("Should have GrowthComponent");
        assert_eq!(growth.total_stages, 5);

        let tradable = entity
            .get_component::<TradableComponentData>()
            .expect("Should have TradableComponent");
        assert_eq!(tradable.base_value, 150);
    }

    #[test]
    fn test_create_entity_blueprint_not_found() {
        let repo = InMemoryBlueprintRepository::new();
        let factory = EntityFactory::new(Arc::new(RwLock::new(repo)));

        let result = factory.create_entity(&"non_existent".to_string());

        assert!(result.is_err());
        match result.err().unwrap() {
            GenesisError::BlueprintNotFound(id) => assert_eq!(id, "non_existent"),
            _ => panic!("Expected BlueprintNotFound error"),
        }
    }

    #[test]
    fn test_repository_store_and_get() {
        let mut repo = InMemoryBlueprintRepository::new();
        let blueprint = Blueprint {
            id: "test_bp".to_string(),
            name: "Test".to_string(),
            description: "".to_string(),
            immutable_traits: vec![],
            components_data: HashMap::new(),
        };
        repo.store_blueprint(blueprint.clone()).unwrap();

        let retrieved = repo.get_blueprint(&"test_bp".to_string()).unwrap();
        assert_eq!(retrieved.id, "test_bp");
    }
}
