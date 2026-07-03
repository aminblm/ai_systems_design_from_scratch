---
layout: default
title: "The Diamond Problem: Why Multiple Inheritance is Architecture’s Trap"
description: "A technical exploration of the Diamond Problem in object-oriented programming, its risks, and how to solve it using interface composition."
---

- Author: **Amin Boulouma**, *Software Engineer*
- **Github source code**: [https://github.com/aminblm/ai_systems_design_from_scratch](https://github.com/aminblm/ai_systems_design_from_scratch)
- **Engineering Blog**: [https://aminblm.github.io/ai_systems_design_from_scratch/blog/](https://aminblm.github.io/ai_systems_design_from_scratch/blog/)

# The Diamond Problem: Why Multiple Inheritance is Architecture’s Trap

In languages that support multiple inheritance (like C++ or Python), you will eventually hit the "Diamond Problem." It sounds like an edge case, but it represents a fundamental flaw in object design that can lead to ambiguous execution paths and maintenance nightmares.



***

### Glossary for Beginners

* **Multiple Inheritance:** A feature where a class can inherit features from more than one parent class.
* **The Diamond Problem:** An ambiguity that arises when two classes inherit from the same base class, and a fourth class inherits from both of those. If the base class has a method, which version does the fourth class use?
* **Method Resolution Order (MRO):** The specific order in which a language looks for methods in a class hierarchy to resolve ambiguities.
* **Composition:** Designing classes by combining objects rather than inheriting all their behaviors.

***

### The Problem: Ambiguous Logic

When `Class D` inherits from `B` and `C`, and both `B` and `C` have overridden a method from `A`, the runtime cannot inherently know which implementation to execute. This ambiguity is why many modern languages (like Java, Rust, or Go) forbid multiple class inheritance entirely.

### Simple Example: The Ambiguity

```python
class Base:
    def greet(self):
        return "Base"

class Left(Base):
    def greet(self):
        return "Left"

class Right(Base):
    def greet(self):
        return "Right"

class Diamond(Left, Right):
    pass

# Which one is called?
d = Diamond()
print(d.greet()) # Result: "Left" because of Python's MRO

```



### Complex Example: Solving via Interface Composition

The "Enterprise" way to solve this is by favoring **Composition over Inheritance**. Instead of trying to "be" two things, your class should "have" two things. This eliminates the diamond structure entirely.

```python
class GreetLeft:
    def greet(self):
        return "Left"

class GreetRight:
    def greet(self):
        return "Right"

class ComposedService:
    """Uses composition to avoid inheritance traps."""
    def __init__(self):
        self.left = GreetLeft()
        self.right = GreetRight()

    def call_both(self):
        return f"{self.left.greet()} and {self.right.greet()}"

# Usage
service = ComposedService()
print(service.call_both()) # Explicitly controlled execution

```


### Why We Choose Composition Over Inheritance

We choose **Composition** over multiple inheritance because it results in **explicit data flow**. In the Diamond Problem, the compiler (or interpreter) makes an implicit decision for you based on the MRO. In Composition, the developer makes an explicit decision by calling the specific component.

### Quick Reference: Inheritance vs. Composition

| Strategy | Ambiguity | Flexibility | Maintenance |
| --- | --- | --- | --- |
| **Multiple Inheritance** | High | Low (Rigid hierarchy) | Difficult |
| **Composition** | None (Explicit) | High (Plug-and-play) | Easy |



### Developer Checklist for Diamond Risks

* [ ] Am I using multiple inheritance just to share a method? If so, consider moving that method into a mixin or a standalone service.
* [ ] Can I achieve this design using interfaces (abstract base classes) instead of full class inheritance?
* [ ] Is my class hierarchy more than two levels deep? If yes, you are building a fragile structure.
* [ ] Does the class have to "be" two things, or just "use" two things?

### Final Takeaway

The Diamond Problem isn't just a language quirk; it is a signal that your domain model is becoming too coupled. If you find yourself needing to inherit from two classes, that is the universe telling you that your classes are doing too much. Break them into components, compose them, and keep your architecture flat and explicit.
