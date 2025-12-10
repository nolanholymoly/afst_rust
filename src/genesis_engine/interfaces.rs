// src/genesis_engine/interfaces.rs

use std::any::Any;

// Marker trait for all components.
pub trait Component: Any {
    fn as_any(&self) -> &dyn Any;
    fn as_any_mut(&mut self) -> &mut dyn Any;
    fn clone_box(&self) -> Box<dyn Component>;
}

// We can clone a Box<dyn Component> because the trait requires clone_box.
impl Clone for Box<dyn Component> {
    fn clone(&self) -> Self {
        self.clone_box()
    }
}

// --- Specific Component Traits from Module 1.2 ---

pub trait LifecycleComponent {
    fn on_create(&self);
    fn on_destroy(&self);
}

pub trait GrowthComponent {
    fn get_current_stage(&self) -> u32;
    fn advance_stage(&mut self);
}

pub trait ProductionComponent {
    fn produce(&self) -> Vec<String>; // Returns a list of blueprint IDs
}

pub trait TradableComponent {
    fn get_price(&self) -> u64;
}

pub trait StealableComponent {
    fn is_stealable(&self) -> bool;
}

pub trait DecayComponent {
    fn decay(&mut self, delta_time: f32);
}
