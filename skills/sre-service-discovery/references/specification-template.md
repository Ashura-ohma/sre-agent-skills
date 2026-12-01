# Specification Template

## Full Template

# Reverse-Engineered Specification: [System/Feature Name]

## Overview
[High-level description based on analysis]

## Architecture Summary

### Technology Stack
- **Language**: [observed language/version]
- **Framework**: [observed framework/version]
- **Database**: [observed database/version]
- **ORM**: [observed ORM/version]

### Module Structure

```text
src/
├── app/          # Application entrypoint
├── users/        # User CRUD operations
├── orders/       # Order processing
└── common/       # Shared utilities
```

### Data Flow
```
Request → Controller → Service → Repository → Database
                                     ↓
                              External APIs
```

## Observed Functional Requirements

### [Module Name]

**OBS-XXX-001**: [Feature Name]
[EARS format requirement]


Evidence: cite actual paths and test observations.

## Unknowns
[Unverified behavior, deployment scope, and missing evidence]
