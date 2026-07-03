### ✅ **Cheatsheet on awaitable objects**

---

#### 🔍 1. **What is an awaitable object?**

An **awaitable** is an object that can be **awaited** in an `async` function. This means it can be used in `await` expressions, and it must be an `awaitable` type.

**Examples of awaitable types:**

- **Async functions** (e.g., `async def my_func()`)
- **Coroutines** (e.g., `async def my_coroutine()`)
- **Futures** (e.g., `asyncio.Future`)
- **Events** (e.g., `asyncio.Event`)
- **Tasks** (e.g., `asyncio.Task`)
- **Promises** (e.g., `asyncio.Future` or `asyncio.Task`)

---

#### 🔍 2. **How to make an object awaitable?**

To make a regular object **awaitable**, you can:

- **Wrap it in an `async` function** (convert it to a coroutine).
- **Use `asyncio.to_coroutine()`** (convert a regular object to a coroutine).
- **Use `async def`** to define an async function.

---

#### 📌 3. **Common awaitable types**

| Type | Example | Description |
|------|---------|-------------|
| **Async Function** | `async def my_func() -> str` | Returns a value that can be awaited. |
| **Coroutine** | `async def my_coroutine() -> None` | A function that can be awaited. |
| **Future** | `asyncio.Future()` | Represents a value that will be computed later. |
| **Event** | `asyncio.Event()` | A signal that can be awaited. |
| **Task** | `asyncio.Task()` | A background process that can be awaited. |
| **Promise** | `asyncio.Promise()` | A future that can be awaited. |

---

#### 🧪 4. **How to convert a regular value to an awaitable**

You can use `asyncio.to_coroutine()` to convert a regular value (like a dictionary) into an awaitable.

```python
from asyncio import to_coroutine

value = {"content": "Cleaned content."}
awaitable = to_coroutine(value)
```

---

#### 🧪 5. **How to create an `awaitable` object**

If you have a class or type that is not awaitable, you can wrap it in an `awaitable` type. For example:

```python
class Result:
    def __init__(self, data: dict):
        self.data = data

Result = Awaitable[MutableMapping[str, Any]]  # Type alias
```

Then, you can create an `awaitable` object:

```python
return Result({"content": "Cleaned content."})
```

---

#### 🧪 6. **Examples**

**A. Convert a regular value to an awaitable:**

```python
from asyncio import to_coroutine

value = {"content": "Cleaned content."}
awaitable = to_coroutine(value)
```

**B. Wrap a function in an async def:**

```python
async def clean_file_skill(tid: str, p: Params) -> Result:
    return Result({"content": "Cleaned content."})
```

**C. Convert a dictionary to an awaitable:**

```python
await to_coroutine({"content": "Cleaned content."})
```

---

### 📝 Summary

| Concept | Description |
|--------|-------------|
| **Awaitable** | An object that can be awaited in an `async` function. |
| **Common types** | `async def`, `coroutine`, `future`, `event`, `task`, `promise`. |
| **How to make it awaitable** | Use `asyncio.to_coroutine()`, wrap in `async def`, or convert to a coroutine. |
| **Examples** | Convert dictionaries, functions, or objects to awaitable using `to_coroutine()` or `async def`. |

---

### ✅ **Final Tip**
Always ensure your return value is an `awaitable` when using `async` functions. For example:

```python
return Result({"content": "Cleaned content."})
```

This ensures your function is compatible with `Result = Awaitable[...]`.