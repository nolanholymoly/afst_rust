// src/genesis_engine/models.rs

use crate::genesis_engine::interfaces::{
    Component, DecayComponent, GrowthComponent, StealableComponent, TradableComponent,
};
use serde::Deserialize;
use std::any::{Any, TypeId};
use std::collections::HashMap;

// --- Type Aliases ---
pub type BlueprintId = String;
pub type EntityId = String;
pub type ComponentMap = HashMap<TypeId, Box<dyn Component>>;

// --- Enumerations ---

#[derive(Debug, Clone, PartialEq, Deserialize)]
pub enum Rarity {
    Common,
    Uncommon,
    Rare,
    Epic,
    Legendary,
}

#[derive(Debug, Clone, PartialEq, Deserialize)]
pub enum Trait {
    Organic,
    Mechanical,
    Building,
    Decorative,
}

// --- Core Data Structures ---

#[derive(Debug, Clone, Deserialize)]
pub struct Blueprint {
    pub id: BlueprintId,
    pub name: String,
    pub description: String,
    pub immutable_traits: Vec<Trait>,
    pub components_data: HashMap<String, serde_json::Value>,
}

pub struct Entity {
    pub id: EntityId,
    pub blueprint_id: BlueprintId,
    pub name: String,
    components: ComponentMap,
}

impl Entity {
    pub fn new(id: EntityId, blueprint_id: BlueprintId, name: String) -> Self {
        Self {
            id,
            blueprint_id,
            name,
            components: HashMap::new(),
        }
    }

    pub fn add_component<T: Component>(&mut self, component: T) {
        self.components
            .insert(TypeId::of::<T>(), Box::new(component));
    }

    pub fn get_component<T: Component>(&self) -> Option<&T> {
        self.components
            .get(&TypeId::of::<T>())
            .and_then(|c| c.as_any().downcast_ref::<T>())
    }

    pub fn get_component_mut<T: Component>(&mut self) -> Option<&mut T> {
        self.components
            .get_mut(&TypeId::of::<T>())
            .and_then(|c| c.as_any_mut().downcast_mut::<T>())
    }

    pub fn has_component<T: Component>(&self) -> bool {
        self.components.contains_key(&TypeId::of::<T>())
    }
}

// --- Concrete Component Structs ---

#[derive(Debug, Clone, Deserialize)]
pub struct GrowthComponentData {
    pub current_stage: u32,
    pub total_stages: u32,
    pub growth_progress: f32,
}
impl Component for GrowthComponentData {
    fn as_any(&self) -> &dyn Any {
        self
    }
    fn as_any_mut(&mut self) -> &mut dyn Any {
        self
    }
    fn clone_box(&self) -> Box<dyn Component> {
        Box::new(self.clone())
    }
}
impl GrowthComponent for GrowthComponentData {
    fn get_current_stage(&self) -> u32 {
        self.current_stage
    }
    fn advance_stage(&mut self) {
        if self.current_stage < self.total_stages {
            self.current_stage += 1;
        }
    }
}

#[derive(Debug, Clone, Deserialize)]
pub struct TradableComponentData {
    pub base_value: u64,
}
impl Component for TradableComponentData {
    fn as_any(&self) -> &dyn Any {
        self
    }
    fn as_any_mut(&mut self) -> &mut dyn Any {
        self
    }
    fn clone_box(&self) -> Box<dyn Component> {
        Box::new(self.clone())
    }
}
impl TradableComponent for TradableComponentData {
    fn get_price(&self) -> u64 {
        self.base_value
    }
}

#[derive(Debug, Clone, Deserialize)]
pub struct StealableComponentData {
    pub vulnerability_factor: f32,
}
impl Component for StealableComponentData {
    fn as_any(&self) -> &dyn Any {
        self
    }
    fn as_any_mut(&mut self) -> &mut dyn Any {
        self
    }
    fn clone_box(&self) -> Box<dyn Component> {
        Box::new(self.clone())
    }
}
impl StealableComponent for StealableComponentData {
    fn is_stealable(&self) -> bool {
        self.vulnerability_factor > 0.0
    }
}

#[derive(Debug, Clone, Deserialize)]
pub struct DecayComponentData {
    pub decay_rate_per_hour: f32,
    pub current_decay: f32,
}
impl Component for DecayComponentData {
    fn as_any(&self) -> &dyn Any {
        self
    }
    fn as_any_mut(&mut self) -> &mut dyn Any {
        self
    }
    fn clone_box(&self) -> Box<dyn Component> {
        Box::new(self.clone())
    }
}
impl DecayComponent for DecayComponentData {
    fn decay(&mut self, delta_time_seconds: f32) {
        self.current_decay += (self.decay_rate_per_hour / 3600.0) * delta_time_seconds;
    }
}
