# ADR-1: Agent-Based Architecture for Todo Application

**Date**: 2026-01-02
**Status**: Proposed
**Feature**: 1-todo-app

## Context

The Todo application needs to be designed with reusability and extensibility in mind to support future phases of development. The specification calls for an agent-based architecture with a clear separation of concerns between the main agent, sub-agents, and reusable skills.

## Decision

We will implement an agent-based architecture with the following components:

- **Main Agent (TodoAgent)**: Handles console input loop, parses commands, delegates to sub-agents, and outputs results
- **Sub-Agent (TaskManagerSubAgent)**: Manages task operations using skills
- **Skills**: Reusable functions for each feature (add_task, delete_task, etc.), taking storage as input

## Rationale

1. **Reusability**: Skills can be reused across different agents or in future phases when storage mechanisms change
2. **Separation of Concerns**: Clear division between command handling, business logic, and data operations
3. **Extensibility**: Easy to add new features by creating new skills without modifying core agent logic
4. **Testability**: Individual components can be tested in isolation

## Consequences

### Positive
- Components are loosely coupled and independently testable
- Skills can be easily swapped when changing storage mechanisms in future phases
- Clear architecture makes the codebase easier to understand and maintain

### Negative
- More complex initial setup compared to a monolithic approach
- Additional overhead of agent communication

## Alternatives Considered

1. **Monolithic approach**: All functionality in a single class - rejected due to poor reusability
2. **MVC architecture**: Traditional model-view-controller - rejected as it doesn't align with the agent-based requirements in the specification

## Links
- Feature Spec: specs/1-todo-app/spec.md
- Implementation Plan: specs/1-todo-app/plan.md