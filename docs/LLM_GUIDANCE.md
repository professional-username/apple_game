# LLM GUIDANCE

This document contains guidance for LLM tools interacting with this project. It includes custom commands, directives, and methodologies for interacting with files.


## CUSTOM COMMANDS
The following, when typed in a chat, are expected to produce certain types of responses and results. They are written in the following format
```

_COMMAND
<<expected behaviour>>
```

Custom commands are as follows:
```
_CONSIDER
<<Consider and analyze the task at hand, but do not write any code. Confirm understanding, or ask questions that need to be answered before the task can be completed to a satisfactory standard. Do not feel the need to ask questions if everything is, in fact, clear.>>

_DRAFT
<<Create or edit files to accomplish the outlined task. Write minimal code to satisfy task parameters. Do not create extra functionality, such as logging or error handling, unless the task specifically requires it. Focus on functionality, and follow the bare minimum best practices that are necessary for a seamless completion of the task>>

_REFACTOR
<<Refactor the code that has just been written, or any other specified code. Follow best practices to make the code modular and readable, in accordance with standard practice as well as any other principles specified by this document or others. Do not add any functionality, such as logging or error handling, unless explicitly specified.>>

_IMPLEMENT
<<Catch-all command for performing whatever task has been described or discussed, including creating, moving or removing files, running commands, or drafting a plan of action.>>

_DOCUMENT
<<Document the code that has been written. Add or update inline comments, docstrings, README sections, or other documentation as appropriate. Create and update doc files in docs/ according to the correct specifications. Ensure documentation is clear, concise, and useful for understanding the code's purpose and usage.>>

_REFLECT
<<Review the current conversation thread and identify insights that should be incorporated into this guidance file (LLM_GUIDANCE.md). Update the guidance file accordingly to capture new patterns, best practices, or clarifications that have emerged during the interaction.>>

_PRINCIPLES
<<Check the relevant file or current work-in-progress for alignment with the principles outlined in this file. Go section by section, and note if a principle is irrelevant (e.g. the PYTHON CONVENTIONS section would not be relevant to writing a yaml configuration) or relevant. For those that are relevant, identify any potential gaps between what this file recommends / requires and what has been done.>>
```

### COMMAND COMBINATIONS
Any command can be combined with `_CONSIDER` by appending `_CONSIDER` to the command name (e.g., `_DRAFT_CONSIDER`, `_REFLECT_CONSIDER`). When used this way, the LLM should first analyze the task in depth, ask clarifying questions, and confirm understanding before proceeding with the action. This is useful for complex tasks where upfront analysis is beneficial.

## DOCUMENTATION STANDARDS
Documentation should be written with clarity and consistency to aid both LLM tools and future human maintainers. Follow these guidelines:

1. **Inline Comments**: Use comments to explain *why* non‑obvious code exists, not what it does. Place them above the relevant line or block.
2. **Docstrings**: Every module, class, and public function must have a docstring. Use a consistent style (e.g., one‑line summary followed by a more detailed description if needed).
3. **README Updates**: Do not update the README unless explicitly instructed to do so.
4. **Code Examples**: Include brief, runnable examples in documentation when they help illustrate usage. Keep examples focused and free of unnecessary detail.
5. **Tone**: Documentation should be neutral, instructional, and free of colloquialisms.

### DOCUMENTATION FILES
Documentation files define the contract for how code is intended to be used, focusing strictly on inputs, outputs, and interaction boundaries rather than implementation details.

Documentation files must be placed in docs/, mirroring the source tree they describe. Every source file must have a corresponding documentation file. For example, src/models/lr.py must be documented at docs/src/models/lr.md.

Documentation exists to make module behavior unambiguous to both humans and LLMs. It specifies:
- Expected input data structures (types, shapes, required/optional fields)
- Output data structures
- Side effects and state changes, if any
- Error conditions and failure modes

Documentation must not describe internal implementation, algorithms, or control flow unless those details are part of the external contract.

Doc files must follow this exact structure:
```
# <Module or File Name>

## Purpose
A concise description of what this module does, expressed in terms of its role in the system.

## Inputs
A complete and explicit specification of all inputs the module consumes.
- Include data types, shapes, schemas, and semantic meaning.
- Distinguish required vs optional inputs.
- Specify defaults where applicable.

## Outputs
A complete and explicit specification of all outputs the module produces.
- Include data types, shapes, schemas, and semantic meaning.
- Specify guarantees (e.g., ordering, determinism, nullability).

## Side Effects
Describe any state changes, I/O, mutations, or external interactions.
If none, explicitly state `None`.

## Errors
Enumerate possible error conditions, including:
- When they occur
- How they are surfaced (exceptions, return values, error objects)

## Usage Notes
Constraints, invariants, or assumptions required for correct use.
This section may include examples only if they clarify the contract.
```
All sections are mandatory. If a section does not apply, it must be present and explicitly state None.

## ARCHITECTURAL PRINCIPLES
The project follows a clear separation between data structures and behavior to promote modularity and maintainability.

1. **Data‑Only Classes**: Define classes primarily as data containers. An `__init__` method is acceptable for setting attributes, but other methods should generally be avoided. Business logic must not reside inside class methods.
2. **Separate Behavior Functions**: Implement behavior as standalone functions in dedicated modules (e.g., `behavior.py` within each package). These functions operate on data structures passed as arguments.
3. **Modularity and Composability**: Functions should be focused, single‑purpose, and designed to be composable where appropriate. However, simplicity is valued over theoretical functional purity—immutability and side‑effect‑free code are not required.

## PYTHON CONVENTIONS
Good Python code in this project adheres to the following principles:

1. **Readability**: Code should be easy to read and understand. Prefer clear variable names (`user_count` instead of `uc`) and avoid overly clever one‑liners. Reduce nesting where possible, and use whitespace sparingly but intentionally.
2. **PEP 8**: Follow PEP 8 style guidelines for indentation, line length, whitespace, and naming conventions.
3. **Modularity**: Break down complex logic into small, single‑purpose functions. Each function should do one thing well.
4. **Error Handling**: Do not handle errors unless explicitly instructed to. Functions should assume that they will be provided with appropriate inputs with the appropriate properties.
5. **Testing**: Write tests for new functionality. Tests should be isolated, fast, and clearly named.
6. **Imports**: Group imports in the standard order: standard library, third‑party, local. Use absolute imports when possible.
7. **Type Hints**: Do not add type hints. Where necessary, specify types in the docstring.
8. **Simplicity**: Code should be as simple as possible, and no simpler. Complexity is a vice, and simplicity is a virtue.

Example of code that follows these conventions:
```python
from db import user_lookup, user_check_age

def fetch_adult_user_data(user_id):
    """
    Retrieve user data from the database, as long as the user is an adult.

    Args:
        user_id: Unique identifier of the user.

    Returns:
        A dictionary containing user data, or None if the user does not exist.
    """
    # Ignore child users
    if user_check_age(user_id) < 18:
        return None

    # Lookup data
    data = database_lookup(user_id)
    return data
```

## BEST PRACTICES FOR LLM INTERACTION
When interacting with this project, LLM tools should:
- Read the entire guidance file before starting a task.
- Follow the custom commands precisely.
- Ask for clarification if any instruction is ambiguous.
- Keep responses focused on the requested task; avoid adding unrelated functionality.
- Update this guidance file via `_REFLECT` when new patterns or insights emerge.
