// src/genesis_engine/errors.rs

use thiserror::Error;

#[derive(Error, Debug)]
pub enum GenesisError {
    #[error("Blueprint '{0}' not found in any repository.")]
    BlueprintNotFound(String),

    #[error("Component of type ID {0:?} not found on entity '{1}'.")]
    ComponentNotFound(std::any::TypeId, String),

    #[error("Failed to acquire repository lock. This is a critical concurrency error.")]
    RepoLockFailed,

    #[error("Failed to deserialize component data.")]
    ComponentDeserializationFailed(#[from] serde_json::Error),

    #[error("An unknown error occurred.")]
    Unknown,
}
