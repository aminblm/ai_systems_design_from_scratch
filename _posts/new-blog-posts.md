# 1.

Inheritance from the `AISystem` base class should be reserved for modules that act as **Infrastructure Orchestrators**. Because the base class enforces a lifecycle (uninitialized $\rightarrow$ initialized $\rightarrow$ processing $\rightarrow$ idle), any class that inherits from it effectively promises the system: *"I am a manageable component with a predictable state machine."*

Here are the categories of classes that should inherit from `AISystem`:

### 1. Data Ingestion Modules

These classes connect to external sources (APIs, Message Queues, Webhooks). They need to initialize connections (database pools, auth tokens) and then perform a repetitive `execute` cycle to fetch and process data.

* **Example:** `KafkaConsumerSystem`, `RestApiIngestor`.

### 2. Analytical & Transformation Engines

These modules perform heavy processing on data batches. They use the `initialize` hook to load models, configuration weights, or data schemas into memory, ensuring they are "warm" and ready before the first task is executed.

* **Example:** `TextSentimentAnalyzer`, `DataNormalizationEngine`.

### 3. Actuator & Integration Modules

These modules perform the "write" side of your architecture. They need to initialize secure handshakes or persistent sessions with external services (Cloud storage, Microservices, Legacy systems).

* **Example:** `CloudStorageUploader`, `NotificationDispatcher`.

### 4. Controller/Orchestrator Modules

If you have a complex system where one "Manager" module controls ten other sub-modules, the Manager itself should inherit from `AISystem`. This allows the orchestrator to have a `status` (e.g., `INITIALIZED` when all children are ready) and a `run` lifecycle that can be triggered by your main application.

---

### What should NOT inherit from `AISystem`?

To keep your system clean, avoid inheriting from `AISystem` for:

* **Data Models (DTOs):** Simple classes used to pass data (like `UserRequest`, `TaskResult`) should be `dataclasses` or `TypedDict`. They do not have a lifecycle.
* **Utility/Helper Functions:** Modules that perform stateless operations (like `string_formatter`, `date_converter`) do not need initialization or state management. Use simple functions or static classes for these.
* **Strategies:** The `ExecutionStrategy` (the "brain" we discussed earlier) should **not** inherit from `AISystem`. It should be a standalone object that is passed *into* an `AISystem` instance.

### Summary Strategy

Use `AISystem` whenever you need:

1. **Lifecycle Management:** You need to perform "setup" before "work."
2. **Concurrency Protection:** You need thread-safe or async-safe state transitions.
3. **Observability:** You need to report if the module is `IDLE`, `PROCESSING`, or `ERROR` to a central monitoring system.

By standardizing these specific modules under `AISystem`, you create a system that is "self-reporting"—where any part of your platform can ask any other part: *"What is your status, and are you ready for a task?"*

Does this distinction help you categorize your existing code, or would you like to pick a specific module from your project and see how it fits into this structure?

# 2.

"explicit is better than implicit" (Zen of Python)

# 3. MutableMapping vs dict vs Mapping

# 4. No context Switch between learning and coding and building

# 5. TypeVar

# 6. How to: async + lambda

# 7. an object is awaitable when it is returned through the async function (without await keyword)

# 8. use asyncio.gether(p) to gather coroutines at p

# 9. Asyncio is basically creating one event loop to gather all coroutines, in a top down structure, basically starting the event loop, collecting coroutines, and gathering / running them at the end.

It is basically a wrapper of co routines

Or just a batch executor of async functions that return awaitables

and basically even more, a batch executor of awaitables

# 10. Asyncio is concurrency

# 11. You can actually manipulate awaitables within a function without declaring it as async as long as there is no coroutines that were never awaited (warning) / no trailing awaits

# 12. Runing coroutines together: 

async def results() -> tuple[Result, ...]:
    r_t1 = await skill_router.execute(str(uuid.uuid1()), {"skill": "clean_file", "file_path": "path/to/file", "content": "ra/w content."})
    r_t2 = await skill_router.execute(str(uuid.uuid1()), {"skill": "process_file", "file_path": "path/to/file", "content": "Claned content."})
    r_t3 = await skill_router.execute(str(uuid.uuid1()), {"skill": "format_file", "file_path": "path/to/file", "content": "0000 1111"})
    return r_t1, r_t2, r_t3

r_t1, r_t2, r_t3 = asyncio.run(results())

# 13. to convert an object into an awaitable you wrap it inside an async function

# 14. 