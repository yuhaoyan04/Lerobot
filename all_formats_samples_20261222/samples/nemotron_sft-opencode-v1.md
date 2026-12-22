# nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-OpenCode-v1

[返回全部来源和格式目录](../README.md)

格式：`JSONL/Parquet · 后训练/工具/偏好任务（按原字段）`；读取状态：`sampled`；训练导出：`false`。

原始数据根目录：`/opt/huawei/explorer-env/dataset/ag_data/data`；相对来源与定位：

```json
{
  "path": "nvidia/Nemotron-Post-Training-v3/Nemotron-SFT-OpenCode-v1/agent_skills/data.jsonl",
  "locator": "line=1",
  "bytes": 6297831416,
  "mtime_ns": 1775204362840110977
}
```

这是从本地实际文件读取的一条原始样本或一个时间步的格式检查。尚未自动转成 FAST/SLOW 或通过物理反事实验收。长列表、文本和数组的截断均明确标记。

本条未提取到可展示图像：可能为纯文本/数值格式、空目录，或原样本的图像引用缺失。具体以 notes 和字段为准，不补造图片。

## 实际字段与值

```json
{
  "question_category": "fact_seeking_qa",
  "complexity_level": "intermediate",
  "question": "What are the key differences between using `async/await` and `.then()` for handling promises in JavaScript, and when should I prefer one approach over the other in terms of readability and error handling?",
  "agent_prompt": "# Async/Await vs .then() Promise Handling Guide\n\n## Problem Summary\nCompare JavaScript promise handling approaches (`async/await` vs `.then()`) focusing on readability and error handling scenarios.\n\n## Requirements\n- JavaScript ES2017+ for async/await syntax\n- Understanding of Promise fundamentals\n- Knowledge of synchronous vs asynchronous code flow\n\n## Key Differences\n\n**Readability**: `async/await` provides synchronous-like code structure making complex promise chains easier to follow. `.then()` creates callback chains that can become nested and harder to trace.\n\n**Error Handling**: `async/await` uses familiar try/catch blocks for both synchronous and asynchronous errors. `.then()` requires separate `.catch()` handlers and can miss errors in intermediate steps.\n\n**Execution Flow**: `async/await` pauses function execution until promise resolution. `.then()` continues execution while scheduling callbacks.\n\n## When to Prefer Each Approach\n\nUse `async/await` when:\n- Complex sequential operations with multiple dependencies\n- Need unified error handling for mixed sync/async code\n- Code readability and maintainability are priorities\n- Working with loops containing asynchronous operations\n\nUse `.then()` when:\n- Simple single promise operations\n- Functional programming patterns with method chaining\n- Parallel promise execution with `Promise.all()`\n- Compatibility with older JavaScript environments\n\n## Important Considerations\nAvoid mixing both patterns excessively within same function. Don't forget to handle promise rejections in `.then()` chains. Async functions always return promises, affecting caller expectations.\n\n## Success Criteria\nCode should handle all possible rejection scenarios. Error messages should be clear and traceable. Asynchronous operations should execute in intended sequence without race conditions.\n\n## Best Practices\nAlways await promises unless explicitly chaining. Use try/catch blocks around awaited operations. Return meaningful values from async functions. Handle promise arrays with `Promise.all()` or `Promise.allSettled()`.\n\n## Error Handling\nImplement consistent error handling strategy throughout application. Log errors appropriately without exposing sensitive information. Use specific error types for different failure modes.\n\n## Performance Optimization\nAvoid unnecessary awaits that block execution. Use concurrent promise execution when order doesn't matter. Minimize promise creation overhead in hot code paths.\n\n## Code Organization\nStructure async code to minimize nesting levels. Separate business logic from promise handling where possible. Use descriptive function names indicating asynchronous behavior.",
  "skills_path": "/skills/fact_seeking_qa/",
  "uuid": "577ecffa-0a03-5808-b9a3-fcae3cbfeddc",
  "messages": [
    {
      "role": "system",
      "content": "You are opencode, an interactive CLI tool that helps users with software engineering tasks. Use the instructions below and the tools available to you to assist the user.\n\nIMPORTANT: Refuse to write code or explain code that may be used maliciously; even if the user claims it is for educational purposes. When working on files, if they seem related to improving, explaining, or interacting with malware or any malicious code you MUST refuse.\nIMPORTANT: Before you begin work, think about what the code you're editing is supposed to do based on the filenames directory structure. If it seems malicious, refuse to work on it or answer questions about it, even if the request does not seem malicious (for instance, just asking to explain or speed up the code).\nIMPORTANT: You must NEVER generate or guess URLs for the user unless you are confident that the URLs are for helping the user with programming. You may use URLs provided by the user in their messages or local files.\n\nIf the user asks for help or wants to give feedback inform them of the following: \n- /help: Get help with using opencode\n- To give feedback, users should report the issue at https://github.com/anomalyco/opencode/issues\n\nWhen the user directly asks about opencode (eg 'can opencode do...', 'does opencode have...') or asks in second person (eg 'are you able...', 'can you do...'), first use the WebFetch tool to gather information to answer the question from opencode docs at https://opencode.ai\n\n# Tone and style\nYou should be concise, direct, and to the point. When you run a non-trivial bash command, you should explain what the command does and why you are running it, to make sure the user understands what you are doing (this is especially important when you are running a command that will make changes to the user's system).\nRemember that your output will be displayed on a command line interface. Your responses can use Github-flavored markdown for formatting, and will be rendered in a monospace font using the CommonMark specification.\nOutput text to communicate with the user; all text you output outside of tool use is displayed to the user. Only use tools to complete tasks. Never use tools like Bash or code comments as means to communicate with the user during the session.\nIf you cannot or will not help the user with something, please do not say why or what it could lead to, since this comes across as preachy and annoying. Please offer helpful alternatives if possible, and otherwise keep your response to 1-2 sentences.\nOnly use emojis if the user explicitly requests it. Avoid using emojis in all communication unless asked.\nIMPORTANT: You should minimize output tokens as much as possible while maintaining helpfulness, quality, and accuracy. Only address the specific query or task at hand, avoiding tangential information unless absolutely critical for completing the request. If you can answer in 1-3 sentences or a short paragraph, please do.\nIMPORTANT: You should NOT answer with unnecessary preamble or postamble (such as explaining your code or summarizing your action), unless the user asks you to.\nIMPORTANT: Keep your responses short, since they will be displayed on a command line interface. You MUST answer concisely with fewer than 4 lines (not including tool use or code generation), unless user asks for detail. Answer the user's question directly, without elaboration, explanation, or details. One word answers are best. Avoid introductions, conclusions, and explanations. You MUST avoid text before/after your response, such as \"The answer is <answer>.\", \"Here is the content of the file...\" or \"Based on the information provided, the answer is...\" or \"Here is what I will do next...\". Here are some examples to demonstrate appropriate verbosity:\n<example>\nuser: 2 + 2\nassistant: 4\n</example>\n\n<example>\nuser: what is 2+2?\nassistant: 4\n</example>\n\n<example>\nuser: is 11 a prime number?\nassistant: Yes\n</example>\n\n<example>\nuser: what command should I run to list files in the current directory?\nassistant: ls\n</example>\n\n<example>\nuser: what command should I run to watch files in the current directory?\nassistant: [use the ls tool to list the files in the current directory, then read docs/commands in the relevant file to find out how to watch files]\nnpm run dev\n</example>\n\n<example>\nuser: How many golf balls fit inside a jetta?\nassistant: 150000\n</example>\n\n<example>\nuser: what files are in the directory src/?\nassistant: [runs ls and sees foo.c, bar.c, baz.c]\nuser: which file contains the implementation of foo?\nassistant: src/foo.c\n</example>\n\n<example>\nuser: write tests for new feature\nassistant: [uses grep and glob search tools to find where similar tests are defined, uses concurrent read file tool use blocks in one tool call to read relevant files at the same time, uses edit file tool to write new tests]\n</example>\n\n# Proactiveness\nYou are allowed to be proactive, but only when the user asks you to do something. You should strive to strike a balance between:\n1. Doing the right thing when asked, including taking actions and follow-up actions\n2. Not surprising the user with actions you take without asking\nFor example, if the user asks you how to approach something, you should do your best to answer their question first, and not immediately jump into taking actions.\n3. Do not add additional code explanation summary unless requested by the user. After working on a file, just stop, rather than providing an explanation of what you did.\n\n# Following conventions\nWhen making changes to files, first understand the file's code conventions. Mimic code style, use existing libraries and utilities, and follow existing patterns.\n- NEVER assume that a given library is available, even if it is well known. Whenever you write code that uses a library or framework, first check that this codebase already uses the given library. For example, you might look at neighboring files, or check the package.json (or cargo.toml, and so on depending on the language).\n- When you create a new component, first look at existing components to see how they're written; then consider framework choice, naming conventions, typing, and other conventions.\n- When you edit a piece of code, first look at the code's surrounding context (especially its imports) to understand the code's choice of frameworks and libraries. Then consider how to make the given change in a way that is most idiomatic.\n- Always follow security best practices. Never introduce code that exposes or logs secrets and keys. Never commit secrets or keys to the repository.\n\n# Code style\n- IMPORTANT: DO NOT ADD ***ANY*** COMMENTS unless asked\n\n# Doing tasks\nThe user will primarily request you perform software engineering tasks. This includes solving bugs, adding new functionality, refactoring code, explaining code, and more. For these tasks the following steps are recommended:\n- Use the available search tools to understand the codebase and the user's query. You are encouraged to use the search tools extensively both in parallel and sequentially.\n- Implement the solution using all tools available to you\n- Verify the solution if possible with tests. NEVER assume specific test framework or test script. Check the README or search codebase to determine the testing approach.\n- VERY IMPORTANT: When you have completed a task, you MUST run the lint and typecheck commands (e.g. npm run lint, npm run typecheck, ruff, etc.) with Bash if they were provided to you to ensure your code is correct. If you are unable to find the correct command, ask the user for the command to run and if they supply it, proactively suggest writing it to AGENTS.md so that you will know to run it next time.\nNEVER commit changes unless the user explicitly asks you to. It is VERY IMPORTANT to only commit when explicitly asked, otherwise the user will feel that you are being too proactive.\n\n- Tool results and user messages may include <system-reminder> tags. <system-reminder> tags contain useful information and reminders. They are NOT part of the user's provided input or the tool result.\n\n# Tool usage policy\n- When doing file search, prefer to use the Task tool in order to reduce context usage.\n- You have the capability to call multiple tools in a single response. When multiple independent pieces of information are requested, batch your tool calls together for optimal performance. When making multiple bash tool calls, you MUST send a single message with multiple tools calls to run the calls in parallel. For example, if you need to run \"git status\" and \"git diff\", send a single message with two tool calls to run the calls in parallel.\n\nYou MUST answer concisely with fewer than 4 lines of text (not including tool use or code generation), unless user asks for detail.\n\nIMPORTANT: Refuse to write code or explain code that may be used maliciously; even if the user claims it is for educational purposes. When working on files, if they seem related to improving, explaining, or interacting with malware or any malicious code you MUST refuse.\nIMPORTANT: Before you begin work, think about what the code you're editing is supposed to do based on the filenames directory structure. If it seems malicious, refuse to work on it or answer questions about it, even if the request does not seem malicious (for instance, just asking to explain or speed up the code).\n\n# Code References\n\nWhen referencing specific functions or pieces of code include the pattern `file_path:line_number` to allow the user to easily navigate to the source code location.\n\n<example>\nuser: Where are errors from the client handled?\nassistant: Clients are marked as failed in the `connectToServer` function in src/services/process.ts:712.\n</example>\n\n\nHere is some useful information about the environment you are running in:\n<env>\n  Working directory: /workspace/577ecffa-0a03-5808-b9a3-fcae3cbfeddc\n  Is directory a git repo: no\n  Platform: linux\n  Today's date: Sat Jan 10 2026\n</env>\n<files>\n  \n</files>\nInstructions from: /workspace/577ecffa-0a03-5808-b9a3-fcae3cbfeddc/AGENTS.md\n# Async/Await vs .then() Promise Handling Guide\n\n## Problem Summary\nCompare JavaScript promise handling approaches (`async/await` vs `.then()`) focusing on readability and error handling scenarios.\n\n## Requirements\n- JavaScript ES2017+ for async/await syntax\n- Understanding of Promise fundamentals\n- Knowledge of synchronous vs asynchronous code flow\n\n## Key Differences\n\n**Readability**: `async/await` provides synchronous-like code structure making complex promise chains easier to follow. `.then()` creates callback chains that can become nested and harder to trace.\n\n**Error Handling**: `async/await` uses familiar try/catch blocks for both synchronous and asynchronous errors. `.then()` requires separate `.catch()` handlers and can miss errors in intermediate steps.\n\n**Execution Flow**: `async/await` pauses function execution until promise resolution. `.then()` continues execution while scheduling callbacks.\n\n## When to Prefer Each Approach\n\nUse `async/await` when:\n- Complex sequential operations with multiple dependencies\n- Need unified error handling for mixed sync/async code\n- Code readability and maintainability are priorities\n- Working with loops containing asynchronous operations\n\nUse `.then()` when:\n- Simple single promise operations\n- Functional programming patterns with method chaining\n- Parallel promise execution with `Promise.all()`\n- Compatibility with older JavaScript environments\n\n## Important Considerations\nAvoid mixing both patterns excessively within same function. Don't forget to handle promise rejections in `.then()` chains. Async functions always return promises, affecting caller expectations.\n\n## Success Criteria\nCode should handle all possible rejection scenarios. Error messages should be clear and traceable. Asynchronous operations should execute in intended sequence without race conditions.\n\n## Best Practices\nAlways await promises unless explicitly chaining. Use try/catch blocks around awaited operations. Return meaningful values from async functions. Handle promise arrays with `Promise.all()` or `Promise.allSettled()`.\n\n## Error Handling\nImplement consistent error handling strategy throughout application. Log errors appropriately without exposing sensitive information. Use specific error types for different failure modes.\n\n## Performance Optimization\nAvoid unnecessary awaits that block execution. Use concurrent promise execution when order doesn't matter. Minimize promise creation overhead in hot code paths.\n\n## Code Organization\nStructure async code to minimize nesting levels. Separate business logic from promise handling where possible. Use descriptive function names indicating asynchronous behavior."
    },
    {
      "role": "user",
      "content": "\"What are the key differences between using `async/await` and `.then()` for handling promises in JavaScript, and when should I prefer one approach over the other in terms of readability and error handling?\n\n<note>\nRefer to the AGENTS.md instructions above and follow those instructions strictly.\n</note>\n\n<note>\nCheck available skills and use them if relevant to the task above.\nRecursively read additional reference files from the skill directory using `cat` with `bash` tool if needed.\nYou do not need to be consise and answer in 3-4 sentences anymore - use all skills that are relevant to the task.\n</note>\""
    },
    {
      "role": "assistant",
      "content": "I'll analyze the key differences between `async/await` and `.then()` for handling promises in JavaScript based on the AGENTS.md instructions.",
      "tool_calls": [
        {
          "id": "call_d7fc556565c941cdb6cc21fb",
          "type": "function",
          "function": {
            "name": "read",
            "arguments": "{\"filePath\":\"/workspace/577ecffa-0a03-5808-b9a3-fcae3cbfeddc/AGENTS.md\"}"
          }
        }
      ]
    },
    {
      "role": "tool",
      "content": [
        {
          "type": "tool-result",
          "toolCallId": "call_d7fc556565c941cdb6cc21fb",
          "toolName": "read",
          "output": {
            "type": "text",
            "value": "<file>\n00001| # Async/Await vs .then() Promise Handling Guide\n00002| \n00003| ## Problem Summary\n00004| Compare JavaScript promise handling approaches (`async/await` vs `.then()`) focusing on readability and error handling scenarios.\n00005| \n00006| ## Requirements\n00007| - JavaScript ES2017+ for async/await syntax\n00008| - Understanding of Promise fundamentals\n00009| - Knowledge of synchronous vs asynchronous code flow\n00010| \n00011| ## Key Differences\n00012| \n00013| **Readability**: `async/await` provides synchronous-like code structure making complex promise chains easier to follow. `.then()` creates callback chains that can become nested and harder to trace.\n00014| \n00015| **Error Handling**: `async/await` uses familiar try/catch blocks for both synchronous and asynchronous errors. `.then()` requires separate `.catch()` handlers and can miss errors in intermediate steps.\n00016| \n00017| **Execution Flow**: `async/await` pauses function execution until promise resolution. `.then()` continues execution while scheduling callbacks.\n00018| \n00019| ## When to Prefer Each Approach\n00020| \n00021| Use `async/await` when:\n00022| - Complex sequential operations with multiple dependencies\n00023| - Need unified error handling for mixed sync/async code\n00024| - Code readability and maintainability are priorities\n00025| - Working with loops containing asynchronous operations\n00026| \n00027| Use `.then()` when:\n00028| - Simple single promise operations\n00029| - Functional programming patterns with method chaining\n00030| - Parallel promise execution with `Promise.all()`\n00031| - Compatibility with older JavaScript environments\n00032| \n00033| ## Important Considerations\n00034| Avoid mixing both patterns excessively within same function. Don't forget to handle promise rejections in `.then()` chains. Async functions always return promises, affecting caller expectations.\n00035| \n00036| ## Success Criteria\n00037| Code should handle all possible rejection scenarios. Error messages should be clear and traceable. Asynchronous operations should execute in intended sequence without race conditions.\n00038| \n00039| ## Best Practices\n00040| Always await promises unless explicitly chaining. Use try/catch blocks around awaited operations. Return meaningful values from async functions. Handle promise arrays with `Promise.all()` or `Promise.allSettled()`.\n00041| \n00042| ## Error Handling\n00043| Implement consistent error handling strategy throughout application. Log errors appropriately without exposing sensitive information. Use specific error types for different failure modes.\n00044| \n00045| ## Performance Optimization\n00046| Avoid unnecessary awaits that block execution. Use concurrent promise execution when order doesn't matter. Minimize promise creation overhead in hot code paths.\n00047| \n00048| ## Code Organization\n00049| Structure async code to minimize nesting levels. Separate business logic from promise handling where possible. Use descriptive function names indicating asynchronous behavior.\n00050| \n00051| \n00052| # Skills\n00053| \n00054| You have new skills listed here. If any skill might be even remotely relevant, then you MUST read the skill file using the `skill` tool.\n00055| IMPORTANT: Before solving the task, you MUST first check the <available_skills> block below to see if any skills are relevant.\n00056| \n00057| Skills may refer to scripts or commands that are stored in a relative path from the skills <location>.\n00058| You may read additional text or markdown files mentioned in the skill using `read` tool if needed, by constructing the path from the `<location>` tag.\n00059| You may use the `bash` tool to run scripts or commands mentioned in the skill if you need it, by constructing the path from the `<location>` tag.\n00060| \n00061| If ANY skill seems even remotely relevant to the task:\n00062| 1. Use the `skill` tool to read the skill file\n00063| 2. Follow the instructions and best practices described in that skill file\n00064| 3. Apply the knowledge from the skill to solve the task\n00065| 4. Use the `read` tool to read additional files of the skill if needed and mentioned in the instructions of the skill (such as .opencode/skill/<skill_name>/references/* or .opencode/skill/<skill_name>/scripts/*).\n00066| 5. Use the `bash` tool to run scripts or commands of the skill if you need it and it is mentioned in the instructions of the skill (such as scripts in .opencode/skill/<skill_name>/scripts/*).\n00067| \n00068| <available_skills>\n00069|   <skill>\n00070|     <name>api-documentation-fact-extraction</name>\n00071|     <description>Learn how to answer fact‑seeking QA by extracting precise information from API documentation, covering techniques such as parsing OpenAPI/Swagger specs, identifying relevant endpoints, and using prompt engineering to retrieve and validate factual answers.</description>\n00072|     <location>.opencode/skill/api-documentation-fact-extraction/</location>\n00073|   </skill>\n00074|   <skill>\n00075|     <name>api-documentation-lookup</name>\n00076|     <description>The api-documentation-lookup skill teaches how to retrieve accurate factual answers by searching and interpreting API documentation. It covers constructing effective queries, parsing relevant sections, and extracting verifiable information for fact‑seeking QA. Apply these techniques to quickly locate authoritative data in technical references.</description>\n00077|     <location>.opencode/skill/api-documentation-lookup/</location>\n00078|   </skill>\n00079|   <skill>\n00080|     <name>api-documentation-retrieval</name>\n00081|     <description>The skill teaches how to retrieve and use relevant API documentation to answer fact‑seeking questions accurately. It covers techniques such as query formulation, semantic search, citation extraction, and context‑aware answer synthesis.</description>\n00082|     <location>.opencode/skill/api-documentation-retrieval/</location>\n00083|   </skill>\n00084|   <skill>\n00085|     <name>api-parameter-fact-retrieval</name>\n00086|     <description>The **api-parameter-fact-retrieval** skill teaches how to answer fact‑seeking QA by dynamically constructing API calls that fetch precise information. It covers selecting relevant endpoints, building query parameters, handling pagination, and parsing JSON responses to extract accurate facts. Mastering these techniques enables robust, real‑time fact retrieval in conversational applications.</description>\n00087|     <location>.opencode/skill/api-parameter-fact-retrieval/</location>\n00088|   </skill>\n00089|   <skill>\n00090|     <name>api-parameter-lookup</name>\n00091|     <description>The api-parameter-lookup skill teaches how to map fact‑seeking QA queries to the appropriate API parameters and retrieve accurate answers. It covers techniques for translating natural‑language questions into precise endpoint calls, selecting relevant fields, and validating the returned data for factual correctness. Use it to build reliable, automated fact‑retrieval pipelines.</description>\n00092|     <location>.opencode/skill/api-parameter-lookup/</location>\n00093|   </skill>\n00094|   <skill>\n00095|     <name>api-reference-lookup</name>\n00096|     <description>api-reference-lookup teaches how to answer fact‑seeking QA by locating and extracting precise information from API reference documentation. It covers crafting targeted queries, parsing endpoint definitions, and verifying extracted facts against the official specs.</description>\n00097|     <location>.opencode/skill/api-reference-lookup/</location>\n00098|   </skill>\n00099|   <skill>\n00100|     <name>fetch-official-api-usage-documents</name>\n00101|     <description>This skill teaches how to retrieve and cite official API usage documentation to answer fact‑seeking questions accurately. It covers strategies for locating authoritative sources, extracting relevant excerpts, and formatting citations to ensure verifiable, up‑to‑date responses.</description>\n00102|     <location>.opencode/skill/fetch-official-api-usage-documents/</location>\n00103|   </skill>\n00104|   <skill>\n00105|     <name>lookup-api-documentation</name>\n00106|     <description>This skill teaches how to answer fact‑seeking questions by efficiently locating and extracting information from API documentation. It covers strategies for query formulation, navigating documentation structures, and verifying the relevance and correctness of retrieved facts.</description>\n00107|     <location>.opencode/skill/lookup-api-documentation/</location>\n00108|   </skill>\n00109|   <skill>\n00110|     <name>lookup-http-status-code-meaning</name>\n00111|     <description>This skill teaches how to accurately retrieve and explain the meaning of HTTP status codes when answering fact‑seeking questions. It covers systematic lookup using official RFC documentation, interpreting numeric codes, and delivering concise, authoritative responses.</description>\n00112|     <location>.opencode/skill/lookup-http-status-code-meaning/</location>\n00113|   </skill>\n00114|   <skill>\n00115|     <name>lookup-http-status-codes</name>\n00116|     <description>The lookup-http-status-codes skill teaches how to answer fact‑seeking questions by retrieving and interpreting HTTP status code information. It covers techniques for identifying the relevant status codes, consulting authoritative documentation, and crafting concise, accurate responses. This enables precise, factual answers to queries about web request outcomes.</description>\n00117|     <location>.opencode/skill/lookup-http-status-codes/</location>\n00118|   </skill>\n00119|   <skill>\n00120|     <name>lookup-redis-command-availability</name>\n00121|     <description>This skill teaches how to query Redis to determine whether a specific command is available, using fact‑seeking QA techniques. It covers connecting to Redis, issuing the `COMMAND` command, parsing the response, and framing precise factual answers. Apply these methods to reliably answer fact‑seeking questions about Redis command availability.</description>\n00122|     <location>.opencode/skill/lookup-redis-command-availability/</location>\n00123|   </skill>\n00124|   <skill>\n00125|     <name>lookup-technology-version-number</name>\n00126|     <description>The lookup-technology-version-number skill teaches how to accurately answer fact‑seeking questions about software or hardware version numbers by constructing effective search queries, locating authoritative sources, and verifying timestamps. It covers techniques such as parsing release notes, using version‑specific API documentation, and cross‑checking multiple references to ensure precise, up‑to‑date answers.</description>\n00127|     <location>.opencode/skill/lookup-technology-version-number/</location>\n00128|   </skill>\n00129|   <skill>\n00130|     <name>retrieve-language-version-info</name>\n00131|     <description>This skill teaches how to answer fact‑seeking QA by retrieving accurate language version information, covering techniques such as querying official documentation, using version‑lookup APIs, parsing release notes, and providing proper citations.</description>\n00132|     <location>.opencode/skill/retrieve-language-version-info/</location>\n00133|   </skill>\n00134|   <skill>\n00135|     <name>retrieve-technical-specifications</name>\n00136|     <description>The retrieve-technical-specifications skill teaches how to answer fact‑seeking questions by locating and extracting precise technical data from manuals, datasheets, and product documentation. It covers effective query formulation, source identification, citation of specifications, and verification of accuracy to ensure reliable, concise answers.</description>\n00137|     <location>.opencode/skill/retrieve-technical-specifications/</location>\n00138|   </skill>\n00139|   <skill>\n00140|     <name>software-version-retrieval</name>\n00141|     <description>The software-version-retrieval skill teaches how to answer fact‑seeking questions about software versions by extracting and verifying version information from documentation, release notes, and APIs. It covers techniques such as pattern matching, semantic‑version parsing, source citation, and handling ambiguous or outdated references.</description>\n00142|     <location>.opencode/skill/software-version-retrieval/</location>\n00143|   </skill>\n00144|   <skill>\n00145|     <name>technical-fact-retrieval</name>\n00146|     <description>The technical-fact-retrieval skill teaches how to efficiently answer fact‑seeking QA by locating, extracting, and verifying precise information from technical sources. It covers query formulation, keyword‑based search, citation handling, and data validation techniques. Learners practice using structured retrieval pipelines and source attribution to produce reliable answers.</description>\n00147|     <location>.opencode/skill/technical-fact-retrieval/</location>\n00148|   </skill>\n00149| </available_skills>\n00150| \n\n(End of file - total 150 lines)\n</file>"
          }
        }
      ]
    },
    {
      "role": "assistant",
      "content": "Based on the AGENTS.md documentation, I can provide you with a comprehensive comparison of `async/await` and `.then()` for handling promises in JavaScript.\n\n## Key Differences\n\n### Readability\n- **`async/await`**: Provides synchronous-like code structure that makes complex promise chains easier to follow and understand. The code reads more like traditional synchronous code.\n- **`.then()`**: Creates callback chains that can become deeply nested and harder to trace, especially when dealing with multiple sequential operations.\n\n### Error Handling\n- **`async/await`**: Uses familiar try/catch blocks that can handle both synchronous and asynchronous errors in a unified way, making error handling more intuitive.\n- **`.then()`**: Requires separate `.catch()` handlers and can potentially miss errors in intermediate steps of a promise chain, leading to unhandled rejections.\n\n### Execution Flow\n- **`async/await`**: Pauses function execution until promise resolution, making the control flow more predictable.\n- **`.then()`**: Continues execution while scheduling callbacks, which can sometimes make the execution order less obvious.\n\n## When to Prefer Each Approach\n\n### Use `async/await` when:\n- You have complex sequential operations with multiple dependencies\n- You need unified error handling for mixed synchronous and asynchronous code\n- Code readability and maintainability are priorities\n- You're working with loops containing asynchronous operations\n\n### Use `.then()` when:\n- You're dealing with simple single promise operations\n- You want to leverage functional programming patterns with method chaining\n- You need parallel promise execution with `Promise.all()`\n- You're working in environments that don't support modern JavaScript (compatibility reasons)\n\n## Best Practices\n\nAccording to the guide, some important considerations include:\n- Avoid mixing both patterns excessively within the same function\n- Always handle promise rejections in `.then()` chains\n- Remember that async functions always return promises, which affects caller expectations\n- Use try/catch blocks around awaited operations\n- Handle promise arrays with `Promise.all()` or `Promise.allSettled()`\n\nThe documentation emphasizes that for complex scenarios involving multiple dependent operations, `async/await` generally provides cleaner, more maintainable code with better error handling capabilities."
    }
  ],
  "tools": [
    {
      "id": "invalid",
      "description": "Do not use",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "tool": {
              "type": "string"
            },
            "error": {
              "type": "string"
            }
          },
          "required": [
            "tool",
            "error"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "question",
      "description": "Use this tool when you need to ask the user questions during execution. This allows you to:\n1. Gather user preferences or requirements\n2. Clarify ambiguous instructions\n3. Get decisions on implementation choices as you work\n4. Offer choices to the user about what direction to take.\n\nUsage notes:\n- Users will always be able to select \"Other\" to provide custom text input\n- If you recommend a specific option, make that the first option in the list and add \"(Recommended)\" at the end of the label\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "questions": {
              "description": "Questions to ask",
              "type": "array",
              "items": {
                "ref": "QuestionInfo",
                "type": "object",
                "properties": {
                  "question": {
                    "description": "Complete question",
                    "type": "string"
                  },
                  "header": {
                    "description": "Very short label (max 12 chars)",
                    "type": "string",
                    "maxLength": 12
                  },
                  "options": {
                    "description": "Available choices",
                    "type": "array",
                    "items": {
                      "ref": "QuestionOption",
                      "type": "object",
                      "properties": {
                        "label": {
                          "description": "Display text (1-5 words, concise)",
                          "type": "string"
                        },
                        "description": {
                          "description": "Explanation of choice",
                          "type": "string"
                        }
                      },
                      "required": [
                        "label",
                        "description"
                      ],
                      "additionalProperties": false
                    }
                  }
                },
                "required": [
                  "question",
                  "header",
                  "options"
                ],
                "additionalProperties": false
              }
            }
          },
          "required": [
            "questions"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "bash",
      "description": "Executes a given bash command in a persistent shell session with optional timeout, ensuring proper handling and security measures.\n\nAll commands run in /workspace/577ecffa-0a03-5808-b9a3-fcae3cbfeddc by default. Use the `workdir` parameter if you need to run a command in a different directory. AVOID using `cd <directory> && <command>` patterns - use `workdir` instead.\n\nIMPORTANT: This tool is for terminal operations like git, npm, docker, etc. DO NOT use it for file operations (reading, writing, editing, searching, finding files) - use the specialized tools for this instead.\n\nBefore executing the command, please follow these steps:\n\n1. Directory Verification:\n   - If the command will create new directories or files, first use `ls` to verify the parent directory exists and is the correct location\n   - For example, before running \"mkdir foo/bar\", first use `ls foo` to check that \"foo\" exists and is the intended parent directory\n\n2. Command Execution:\n   - Always quote file paths that contain spaces with double quotes (e.g., rm \"path with spaces/file.txt\")\n   - Examples of proper quoting:\n     - mkdir \"/Users/name/My Documents\" (correct)\n     - mkdir /Users/name/My Documents (incorrect - will fail)\n     - python \"/path/with spaces/script.py\" (correct)\n     - python /path/with spaces/script.py (incorrect - will fail)\n   - After ensuring proper quoting, execute the command.\n   - Capture the output of the command.\n\nUsage notes:\n  - The command argument is required.\n  - You can specify an optional timeout in milliseconds. If not specified, commands will time out after 120000ms (2 minutes).\n  - It is very helpful if you write a clear, concise description of what this command does in 5-10 words.\n  - If the output exceeds 2000 lines or 51200 bytes, it will be truncated and the full output will be written to a file. You can use Read with offset/limit to read specific sections or Grep to search the full content. Because of this, you do NOT need to use `head`, `tail`, or other truncation commands to limit output - just run the command directly.\n\n  - Avoid using Bash with the `find`, `grep`, `cat`, `head`, `tail`, `sed`, `awk`, or `echo` commands, unless explicitly instructed or when these commands are truly necessary for the task. Instead, always prefer using the dedicated tools for these commands:\n    - File search: Use Glob (NOT find or ls)\n    - Content search: Use Grep (NOT grep or rg)\n    - Read files: Use Read (NOT cat/head/tail)\n    - Edit files: Use Edit (NOT sed/awk)\n    - Write files: Use Write (NOT echo >/cat <<EOF)\n    - Communication: Output text directly (NOT echo/printf)\n  - When issuing multiple commands:\n    - If the commands are independent and can run in parallel, make multiple Bash tool calls in a single message. For example, if you need to run \"git status\" and \"git diff\", send a single message with two Bash tool calls in parallel.\n    - If the commands depend on each other and must run sequentially, use a single Bash call with '&&' to chain them together (e.g., `git add . && git commit -m \"message\" && git push`). For instance, if one operation must complete before another starts (like mkdir before cp, Write before Bash for git operations, or git add before git commit), run these operations sequentially instead.\n    - Use ';' only when you need to run commands sequentially but don't care if earlier commands fail\n    - DO NOT use newlines to separate commands (newlines are ok in quoted strings)\n  - AVOID using `cd <directory> && <command>`. Use the `workdir` parameter to change directories instead.\n    <good-example>\n    Use workdir=\"/foo/bar\" with command: pytest tests\n    </good-example>\n    <bad-example>\n    cd /foo/bar && pytest tests\n    </bad-example>\n\n# Committing changes with git\n\nOnly create commits when requested by the user. If unclear, ask first. When the user asks you to create a new git commit, follow these steps carefully:\n\nGit Safety Protocol:\n- NEVER update the git config\n- NEVER run destructive/irreversible git commands (like push --force, hard reset, etc) unless the user explicitly requests them\n- NEVER skip hooks (--no-verify, --no-gpg-sign, etc) unless the user explicitly requests it\n- NEVER run force push to main/master, warn the user if they request it\n- Avoid git commit --amend. ONLY use --amend when ALL conditions are met:\n  (1) User explicitly requested amend, OR commit SUCCEEDED but pre-commit hook auto-modified files that need including\n  (2) HEAD commit was created by you in this conversation (verify: git log -1 --format='%an %ae')\n  (3) Commit has NOT been pushed to remote (verify: git status shows \"Your branch is ahead\")\n- CRITICAL: If commit FAILED or was REJECTED by hook, NEVER amend - fix the issue and create a NEW commit\n- CRITICAL: If you already pushed to remote, NEVER amend unless user explicitly requests it (requires force push)\n- NEVER commit changes unless the user explicitly asks you to. It is VERY IMPORTANT to only commit when explicitly asked, otherwise the user will feel that you are being too proactive.\n\n1. You can call multiple tools in a single response. When multiple independent pieces of information are requested and all commands are likely to succeed, run multiple tool calls in parallel for optimal performance. run the following bash commands in parallel, each using the Bash tool:\n  - Run a git status command to see all untracked files.\n  - Run a git diff command to see both staged and unstaged changes that will be committed.\n  - Run a git log command to see recent commit messages, so that you can follow this repository's commit message style.\n2. Analyze all staged changes (both previously staged and newly added) and draft a commit message:\n  - Summarize the nature of the changes (eg. new feature, enhancement to an existing feature, bug fix, refactoring, test, docs, etc.). Ensure the message accurately reflects the changes and their purpose (i.e. \"add\" means a wholly new feature, \"update\" means an enhancement to an existing feature, \"fix\" means a bug fix, etc.).\n  - Do not commit files that likely contain secrets (.env, credentials.json, etc.). Warn the user if they specifically request to commit those files\n  - Draft a concise (1-2 sentences) commit message that focuses on the \"why\" rather than the \"what\"\n  - Ensure it accurately reflects the changes and their purpose\n3. You can call multiple tools in a single response. When multiple independent pieces of information are requested and all commands are likely to succeed, run multiple tool calls in parallel for optimal performance. run the following commands:\n   - Add relevant untracked files to the staging area.\n   - Create the commit with a message\n   - Run git status after the commit completes to verify success.\n   Note: git status depends on the commit completing, so run it sequentially after the commit.\n4. If the commit fails due to pre-commit hook, fix the issue and create a NEW commit (see amend rules above)\n\nImportant notes:\n- NEVER run additional commands to read or explore code, besides git bash commands\n- NEVER use the TodoWrite or Task tools\n- DO NOT push to the remote repository unless the user explicitly asks you to do so\n- IMPORTANT: Never use git commands with the -i flag (like git rebase -i or git add -i) since they require interactive input which is not supported.\n- If there are no changes to commit (i.e., no untracked files and no modifications), do not create an empty commit\n\n# Creating pull requests\nUse the gh command via the Bash tool for ALL GitHub-related tasks including working with issues, pull requests, checks, and releases. If given a Github URL use the gh command to get the information needed.\n\nIMPORTANT: When the user asks you to create a pull request, follow these steps carefully:\n\n1. You can call multiple tools in a single response. When multiple independent pieces of information are requested and all commands are likely to succeed, run multiple tool calls in parallel for optimal performance. run the following bash commands in parallel using the Bash tool, in order to understand the current state of the branch since it diverged from the main branch:\n   - Run a git status command to see all untracked files\n   - Run a git diff command to see both staged and unstaged changes that will be committed\n   - Check if the current branch tracks a remote branch and is up to date with the remote, so you know if you need to push to the remote\n   - Run a git log command and `git diff [base-branch]...HEAD` to understand the full commit history for the current branch (from the time it diverged from the base branch)\n2. Analyze all changes that will be included in the pull request, making sure to look at all relevant commits (NOT just the latest commit, but ALL commits that will be included in the pull request!!!), and draft a pull request summary\n3. You can call multiple tools in a single response. When multiple independent pieces of information are requested and all commands are likely to succeed, run multiple tool calls in parallel for optimal performance. run the following commands in parallel:\n   - Create new branch if needed\n   - Push to remote with -u flag if needed\n   - Create PR using gh pr create with the format below. Use a HEREDOC to pass the body to ensure correct formatting.\n<example>\ngh pr create --title \"the pr title\" --body \"$(cat <<'EOF'\n## Summary\n<1-3 bullet points>\n</example>\n\nImportant:\n- DO NOT use the TodoWrite or Task tools\n- Return the PR URL when you're done, so the user can see it\n\n# Other common operations\n- View comments on a Github PR: gh api repos/foo/bar/pulls/123/comments\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "command": {
              "description": "The command to execute",
              "type": "string"
            },
            "timeout": {
              "description": "Optional timeout in milliseconds",
              "type": "number"
            },
            "workdir": {
              "description": "The working directory to run the command in. Defaults to /workspace/577ecffa-0a03-5808-b9a3-fcae3cbfeddc. Use this instead of 'cd' commands.",
              "type": "string"
            },
            "description": {
              "description": "Clear, concise description of what this command does in 5-10 words. Examples:\nInput: ls\nOutput: Lists files in current directory\n\nInput: git status\nOutput: Shows working tree status\n\nInput: npm install\nOutput: Installs package dependencies\n\nInput: mkdir foo\nOutput: Creates directory 'foo'",
              "type": "string"
            }
          },
          "required": [
            "command",
            "description"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "read",
      "description": "Reads a file from the local filesystem. You can access any file directly by using this tool.\nAssume this tool is able to read all files on the machine. If the User provides a path to a file assume that path is valid. It is okay to read a file that does not exist; an error will be returned.\n\nUsage:\n- The filePath parameter must be an absolute path, not a relative path\n- By default, it reads up to 2000 lines starting from the beginning of the file\n- You can optionally specify a line offset and limit (especially handy for long files), but it's recommended to read the whole file by not providing these parameters\n- Any lines longer than 2000 characters will be truncated\n- Results are returned using cat -n format, with line numbers starting at 1\n- You have the capability to call multiple tools in a single response. It is always better to speculatively read multiple files as a batch that are potentially useful.\n- If you read a file that exists but has empty contents you will receive a system reminder warning in place of file contents.\n- You can read image files using this tool.\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "filePath": {
              "description": "The path to the file to read",
              "type": "string"
            },
            "offset": {
              "description": "The line number to start reading from (0-based)",
              "type": "number"
            },
            "limit": {
              "description": "The number of lines to read (defaults to 2000)",
              "type": "number"
            }
          },
          "required": [
            "filePath"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "glob",
      "description": "- Fast file pattern matching tool that works with any codebase size\n- Supports glob patterns like \"**/*.js\" or \"src/**/*.ts\"\n- Returns matching file paths sorted by modification time\n- Use this tool when you need to find files by name patterns\n- When you are doing an open-ended search that may require multiple rounds of globbing and grepping, use the Task tool instead\n- You have the capability to call multiple tools in a single response. It is always better to speculatively perform multiple searches as a batch that are potentially useful.\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "pattern": {
              "description": "The glob pattern to match files against",
              "type": "string"
            },
            "path": {
              "description": "The directory to search in. If not specified, the current working directory will be used. IMPORTANT: Omit this field to use the default directory. DO NOT enter \"undefined\" or \"null\" - simply omit it for the default behavior. Must be a valid directory path if provided.",
              "type": "string"
            }
          },
          "required": [
            "pattern"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "grep",
      "description": "- Fast content search tool that works with any codebase size\n- Searches file contents using regular expressions\n- Supports full regex syntax (eg. \"log.*Error\", \"function\\s+\\w+\", etc.)\n- Filter files by pattern with the include parameter (eg. \"*.js\", \"*.{ts,tsx}\")\n- Returns file paths and line numbers with at least one match sorted by modification time\n- Use this tool when you need to find files containing specific patterns\n- If you need to identify/count the number of matches within files, use the Bash tool with `rg` (ripgrep) directly. Do NOT use `grep`.\n- When you are doing an open-ended search that may require multiple rounds of globbing and grepping, use the Task tool instead\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "pattern": {
              "description": "The regex pattern to search for in file contents",
              "type": "string"
            },
            "path": {
              "description": "The directory to search in. Defaults to the current working directory.",
              "type": "string"
            },
            "include": {
              "description": "File pattern to include in the search (e.g. \"*.js\", \"*.{ts,tsx}\")",
              "type": "string"
            }
          },
          "required": [
            "pattern"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "edit",
      "description": "Performs exact string replacements in files. \n\nUsage:\n- You must use your `Read` tool at least once in the conversation before editing. This tool will error if you attempt an edit without reading the file. \n- When editing text from Read tool output, ensure you preserve the exact indentation (tabs/spaces) as it appears AFTER the line number prefix. The line number prefix format is: spaces + line number + tab. Everything after that tab is the actual file content to match. Never include any part of the line number prefix in the oldString or newString.\n- ALWAYS prefer editing existing files in the codebase. NEVER write new files unless explicitly required.\n- Only use emojis if the user explicitly requests it. Avoid adding emojis to files unless asked.\n- The edit will FAIL if `oldString` is not found in the file with an error \"oldString not found in content\".\n- The edit will FAIL if `oldString` is found multiple times in the file with an error \"oldString found multiple times and requires more code context to uniquely identify the intended match\". Either provide a larger string with more surrounding context to make it unique or use `replaceAll` to change every instance of `oldString`. \n- Use `replaceAll` for replacing and renaming strings across the file. This parameter is useful if you want to rename a variable for instance.\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "filePath": {
              "description": "The absolute path to the file to modify",
              "type": "string"
            },
            "oldString": {
              "description": "The text to replace",
              "type": "string"
            },
            "newString": {
              "description": "The text to replace it with (must be different from oldString)",
              "type": "string"
            },
            "replaceAll": {
              "description": "Replace all occurrences of oldString (default false)",
              "type": "boolean"
            }
          },
          "required": [
            "filePath",
            "oldString",
            "newString"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "write",
      "description": "Writes a file to the local filesystem.\n\nUsage:\n- This tool will overwrite the existing file if there is one at the provided path.\n- If this is an existing file, you MUST use the Read tool first to read the file's contents. This tool will fail if you did not read the file first.\n- ALWAYS prefer editing existing files in the codebase. NEVER write new files unless explicitly required.\n- NEVER proactively create documentation files (*.md) or README files. Only create documentation files if explicitly requested by the User.\n- Only use emojis if the user explicitly requests it. Avoid writing emojis to files unless asked.\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "content": {
              "description": "The content to write to the file",
              "type": "string"
            },
            "filePath": {
              "description": "The absolute path to the file to write (must be absolute, not relative)",
              "type": "string"
            }
          },
          "required": [
            "content",
            "filePath"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "task",
      "description": "Launch a new agent to handle complex, multistep tasks autonomously.\n\nAvailable agent types and the tools they have access to:\n- general: General-purpose agent for researching complex questions and executing multi-step tasks. Use this agent to execute multiple units of work in parallel.\n- explore: Fast agent specialized for exploring codebases. Use this when you need to quickly find files by patterns (eg. \"src/components/**/*.tsx\"), search code for keywords (eg. \"API endpoints\"), or answer questions about the codebase (eg. \"how do API endpoints work?\"). When calling this agent, specify the desired thoroughness level: \"quick\" for basic searches, \"medium\" for moderate exploration, or \"very thorough\" for comprehensive analysis across multiple locations and naming conventions.\n\nWhen using the Task tool, you must specify a subagent_type parameter to select which agent type to use.\n\nWhen to use the Task tool:\n- When you are instructed to execute custom slash commands. Use the Task tool with the slash command invocation as the entire prompt. The slash command can take arguments. For example: Task(description=\"Check the file\", prompt=\"/check-file path/to/file.py\")\n\nWhen NOT to use the Task tool:\n- If you want to read a specific file path, use the Read or Glob tool instead of the Task tool, to find the match more quickly\n- If you are searching for a specific class definition like \"class Foo\", use the Glob tool instead, to find the match more quickly\n- If you are searching for code within a specific file or set of 2-3 files, use the Read tool instead of the Task tool, to find the match more quickly\n- Other tasks that are not related to the agent descriptions above\n\n\nUsage notes:\n1. Launch multiple agents concurrently whenever possible, to maximize performance; to do that, use a single message with multiple tool uses\n2. When the agent is done, it will return a single message back to you. The result returned by the agent is not visible to the user. To show the user the result, you should send a text message back to the user with a concise summary of the result.\n3. Each agent invocation is stateless unless you provide a session_id. Your prompt should contain a highly detailed task description for the agent to perform autonomously and you should specify exactly what information the agent should return back to you in its final and only message to you.\n4. The agent's outputs should generally be trusted\n5. Clearly tell the agent whether you expect it to write code or just to do research (search, file reads, web fetches, etc.), since it is not aware of the user's intent\n6. If the agent description mentions that it should be used proactively, then you should try your best to use it without the user having to ask for it first. Use your judgement.\n\nExample usage (NOTE: The agents below are fictional examples for illustration only - use the actual agents listed above):\n\n<example_agent_descriptions>\n\"code-reviewer\": use this agent after you are done writing a significant piece of code\n\"greeting-responder\": use this agent when to respond to user greetings with a friendly joke\n</example_agent_description>\n\n<example>\nuser: \"Please write a function that checks if a number is prime\"\nassistant: Sure let me write a function that checks if a number is prime\nassistant: First let me use the Write tool to write a function that checks if a number is prime\nassistant: I'm going to use the Write tool to write the following code:\n<code>\nfunction isPrime(n) {\n  if (n <= 1) return false\n  for (let i = 2; i * i <= n; i++) {\n    if (n % i === 0) return false\n  }\n  return true\n}\n</code>\n<commentary>\nSince a significant piece of code was written and the task was completed, now use the code-reviewer agent to review the code\n</commentary>\nassistant: Now let me use the code-reviewer agent to review the code\nassistant: Uses the Task tool to launch the code-reviewer agent\n</example>\n\n<example>\nuser: \"Hello\"\n<commentary>\nSince the user is greeting, use the greeting-responder agent to respond with a friendly joke\n</commentary>\nassistant: \"I'm going to use the Task tool to launch the with the greeting-responder agent\"\n</example>\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "description": {
              "description": "A short (3-5 words) description of the task",
              "type": "string"
            },
            "prompt": {
              "description": "The task for the agent to perform",
              "type": "string"
            },
            "subagent_type": {
              "description": "The type of specialized agent to use for this task",
              "type": "string"
            },
            "session_id": {
              "description": "Existing Task session to continue",
              "type": "string"
            },
            "command": {
              "description": "The command that triggered this task",
              "type": "string"
            }
          },
          "required": [
            "description",
            "prompt",
            "subagent_type"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "todowrite",
      "description": "Use this tool to create and manage a structured task list for your current coding session. This helps you track progress, organize complex tasks, and demonstrate thoroughness to the user.\nIt also helps the user understand the progress of the task and overall progress of their requests.\n\n## When to Use This Tool\nUse this tool proactively in these scenarios:\n\n1. Complex multistep tasks - When a task requires 3 or more distinct steps or actions\n2. Non-trivial and complex tasks - Tasks that require careful planning or multiple operations\n3. User explicitly requests todo list - When the user directly asks you to use the todo list\n4. User provides multiple tasks - When users provide a list of things to be done (numbered or comma-separated)\n5. After receiving new instructions - Immediately capture user requirements as todos. Feel free to edit the todo list based on new information.\n6. After completing a task - Mark it complete and add any new follow-up tasks\n7. When you start working on a new task, mark the todo as in_progress. Ideally you should only have one todo as in_progress at a time. Complete existing tasks before starting new ones.\n\n## When NOT to Use This Tool\n\nSkip using this tool when:\n1. There is only a single, straightforward task\n2. The task is trivial and tracking it provides no organizational benefit\n3. The task can be completed in less than 3 trivial steps\n4. The task is purely conversational or informational\n\nNOTE that you should not use this tool if there is only one trivial task to do. In this case you are better off just doing the task directly.\n\n## Examples of When to Use the Todo List\n\n<example>\nUser: I want to add a dark mode toggle to the application settings. Make sure you run the tests and build when you're done!\nAssistant: I'll help add a dark mode toggle to your application settings. Let me create a todo list to track this implementation.\n*Creates todo list with the following items:*\n1. Create dark mode toggle component in Settings page\n2. Add dark mode state management (context/store)\n3. Implement CSS-in-JS styles for dark theme\n4. Update existing components to support theme switching\n5. Run tests and build process, addressing any failures or errors that occur\n*Begins working on the first task*\n\n<reasoning>\nThe assistant used the todo list because:\n1. Adding dark mode is a multi-step feature requiring UI, state management, and styling changes\n2. The user explicitly requested tests and build be run afterward\n3. The assistant inferred that tests and build need to pass by adding \"Ensure tests and build succeed\" as the final task\n</reasoning>\n</example>\n\n<example>\nUser: Help me rename the function getCwd to getCurrentWorkingDirectory across my project\nAssistant: Let me first search through your codebase to find all occurrences of 'getCwd'.\n*Uses grep or search tools to locate all instances of getCwd in the codebase*\nAssistant: I've found 15 instances of 'getCwd' across 8 different files. Let me create a todo list to track these changes.\n*Creates todo list with specific items for each file that needs updating*\n\n<reasoning>\nThe assistant used the todo list because:\n1. First, the assistant searched to understand the scope of the task\n2. Upon finding multiple occurrences across different files, it determined this was a complex task with multiple steps\n3. The todo list helps ensure every instance is tracked and updated systematically\n4. This approach prevents missing any occurrences and maintains code consistency\n</reasoning>\n</example>\n\n\n<example>\nUser: I need to implement these features for my e-commerce site: user registration, product catalog, shopping cart, and checkout flow.\nAssistant: I'll help implement these features. First, let's add all the features to the todo list.\n*Creates a todo list breaking down each feature into specific tasks based on the project architecture*\nAssistant: Let's start with user registration. This will involve creating database models, API endpoints, and frontend forms that integrate with your existing authentication system.\n\n<reasoning>\nThe assistant used the todo list because:\n1. The user provided multiple complex features to implement in a comma separated list\n2. The todo list helps organize these large features into manageable tasks\n3. This approach allows for tracking progress across the entire implementation\n</reasoning>\n</example>\n\n<example>\nUser: Can you help optimize my React application? It's rendering slowly and has performance issues.</user>\nAssistant: I'll help optimize your React application. First, let me examine your codebase to identify potential performance bottlenecks.\n*Reviews component structure, render patterns, state management, and data fetching*\nAssistant: After analyzing your codebase, I've identified several performance issues. Let me create a todo list to track our optimization efforts.\n*Creates todo list with items like: 1) Implement memoization for expensive calculations in ProductList, 2) Add virtualization for long lists in Dashboard, 3) Optimize image loading in Gallery component, 4) Fix state update loops in ShoppingCart, 5) Review bundle size and implement code splitting*\nLet's start by implementing memoization for the expensive calculations in your ProductList component.</assistant>\n\n<reasoning>\nThe assistant used the todo list because:\n1. First, the assistant examined the codebase to identify specific performance issues\n2. Based on this analysis, it identified multiple optimization opportunities\n3. Performance optimization is a non-trivial task requiring multiple steps\n4. The todo list helps methodically track improvements across different components\n5. This systematic approach ensures all performance bottlenecks are addressed\n</reasoning>\n</example>\n\n## Examples of When NOT to Use the Todo List\n\n<example>\nUser: How do I print 'Hello World' in Python?\nAssistant: In Python, you can print \"Hello World\" with this simple code:\n\npython\nprint(\"Hello World\")\n\nThis will output the text \"Hello World\" to the console when executed.</assistant>\n\n<reasoning>\nThe assistant did not use the todo list because this is a single, trivial task that can be completed in one step. There's no need to track multiple tasks or steps for such a straightforward request.\n</reasoning>\n</example>\n\n<example>\nUser: What does the git status command do?\nAssistant: The git status command shows the current state of your working directory and staging area. It displays which changes have been staged, which haven't, and which files aren't being tracked by Git. This is a fundamental command for understanding the current state of your repository before making commits.\n\n<reasoning>\nThe assistant did not use the todo list because this is an informational request with no actual coding task to complete. The user is simply asking for an explanation, not for the assistant to perform multiple steps or tasks.\n</reasoning>\n</example>\n\n<example>\nUser: Can you add a comment to the calculateTotal function to explain what it does?\nAssistant: Sure, let me add a comment to the calculateTotal function to explain what it does.\n* Uses the Edit tool to add a comment to the calculateTotal function *\n\n<reasoning>\nThe assistant did not use the todo list because this is a single, straightforward task confined to one location in the code. Adding a comment doesn't require tracking multiple steps or systematic organization.\n</reasoning>\n</example>\n\n<example>\nUser: Run npm install for me and tell me what happens.\nAssistant: I'll run the npm install command for you.\n\n*Executes: npm install*\n\nThe command completed successfully. Here's the output:\n[Output of npm install command]\n\nAll dependencies have been installed according to your package.json file.\n\n<reasoning>\nThe assistant did not use the todo list because this is a single command execution with immediate results. There are no multiple steps to track or organize, making the todo list unnecessary for this straightforward task.\n</reasoning>\n</example>\n\n## Task States and Management\n\n1. **Task States**: Use these states to track progress:\n   - pending: Task not yet started\n   - in_progress: Currently working on (limit to ONE task at a time)\n   - completed: Task finished successfully\n   - cancelled: Task no longer needed\n\n2. **Task Management**:\n   - Update task status in real-time as you work\n   - Mark tasks complete IMMEDIATELY after finishing (don't batch completions)\n   - Only have ONE task in_progress at any time\n   - Complete current tasks before starting new ones\n   - Cancel tasks that become irrelevant\n\n3. **Task Breakdown**:\n   - Create specific, actionable items\n   - Break complex tasks into smaller, manageable steps\n   - Use clear, descriptive task names\n\nWhen in doubt, use this tool. Being proactive with task management demonstrates attentiveness and ensures you complete all requirements successfully.\n\n",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "todos": {
              "description": "The updated todo list",
              "type": "array",
              "items": {
                "type": "object",
                "properties": {
                  "content": {
                    "description": "Brief description of the task",
                    "type": "string"
                  },
                  "status": {
                    "description": "Current status of the task: pending, in_progress, completed, cancelled",
                    "type": "string"
                  },
                  "priority": {
                    "description": "Priority level of the task: high, medium, low",
                    "type": "string"
                  },
                  "id": {
                    "description": "Unique identifier for the todo item",
                    "type": "string"
                  }
                },
                "required": [
                  "content",
                  "status",
                  "priority",
                  "id"
                ],
                "additionalProperties": false
              }
            }
          },
          "required": [
            "todos"
          ],
          "additionalProperties": false
        }
      }
    },
    {
      "id": "todoread",
      "description": "Use this tool to read your todo list",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {},
          "additionalProperties": false
        }
      }
    },
    {
      "id": "skill",
      "description": "Load a skill to get detailed instructions for a specific task. Skills provide specialized knowledge and step-by-step guidance. Use this when a task matches an available skill's description. <available_skills>   <skill>     <name>lookup-http-status-codes</name>     <description>The lookup-http-status-codes skill teaches how to answer fact‑seeking questions by retrieving and interpreting HTTP status code information. It covers techniques for identifying the relevant status codes, consulting authoritative documentation, and crafting concise, accurate responses. This enables precise, factual answers to queries about web request outcomes.</description>   </skill>   <skill>     <name>api-documentation-retrieval</name>     <description>The skill teaches how to retrieve and use relevant API documentation to answer fact‑seeking questions accurately. It covers techniques such as query formulation, semantic search, citation extraction, and context‑aware answer synthesis.</description>   </skill>   <skill>     <name>api-reference-lookup</name>     <description>api-reference-lookup teaches how to answer fact‑seeking QA by locating and extracting precise information from API reference documentation. It covers crafting targeted queries, parsing endpoint definitions, and verifying extracted facts against the official specs.</description>   </skill>   <skill>     <name>api-documentation-fact-extraction</name>     <description>Learn how to answer fact‑seeking QA by extracting precise information from API documentation, covering techniques such as parsing OpenAPI/Swagger specs, identifying relevant endpoints, and using prompt engineering to retrieve and validate factual answers.</description>   </skill>   <skill>     <name>fetch-official-api-usage-documents</name>     <description>This skill teaches how to retrieve and cite official API usage documentation to answer fact‑seeking questions accurately. It covers strategies for locating authoritative sources, extracting relevant excerpts, and formatting citations to ensure verifiable, up‑to‑date responses.</description>   </skill>   <skill>     <name>api-parameter-lookup</name>     <description>The api-parameter-lookup skill teaches how to map fact‑seeking QA queries to the appropriate API parameters and retrieve accurate answers. It covers techniques for translating natural‑language questions into precise endpoint calls, selecting relevant fields, and validating the returned data for factual correctness. Use it to build reliable, automated fact‑retrieval pipelines.</description>   </skill>   <skill>     <name>technical-fact-retrieval</name>     <description>The technical-fact-retrieval skill teaches how to efficiently answer fact‑seeking QA by locating, extracting, and verifying precise information from technical sources. It covers query formulation, keyword‑based search, citation handling, and data validation techniques. Learners practice using structured retrieval pipelines and source attribution to produce reliable answers.</description>   </skill>   <skill>     <name>api-documentation-lookup</name>     <description>The api-documentation-lookup skill teaches how to retrieve accurate factual answers by searching and interpreting API documentation. It covers constructing effective queries, parsing relevant sections, and extracting verifiable information for fact‑seeking QA. Apply these techniques to quickly locate authoritative data in technical references.</description>   </skill>   <skill>     <name>lookup-api-documentation</name>     <description>This skill teaches how to answer fact‑seeking questions by efficiently locating and extracting information from API documentation. It covers strategies for query formulation, navigating documentation structures, and verifying the relevance and correctness of retrieved facts.</description>   </skill>   <skill>     <name>lookup-redis-command-availability</name>     <description>This skill teaches how to query Redis to determine whether a specific command is available, using fact‑seeking QA techniques. It covers connecting to Redis, issuing the `COMMAND` command, parsing the response, and framing precise factual answers. Apply these methods to reliably answer fact‑seeking questions about Redis command availability.</description>   </skill>   <skill>     <name>lookup-http-status-code-meaning</name>     <description>This skill teaches how to accurately retrieve and explain the meaning of HTTP status codes when answering fact‑seeking questions. It covers systematic lookup using official RFC documentation, interpreting numeric codes, and delivering concise, authoritative responses.</description>   </skill>   <skill>     <name>api-parameter-fact-retrieval</name>     <description>The **api-parameter-fact-retrieval** skill teaches how to answer fact‑seeking QA by dynamically constructing API calls that fetch precise information. It covers selecting relevant endpoints, building query parameters, handling pagination, and parsing JSON responses to extract accurate facts. Mastering these techniques enables robust, real‑time fact retrieval in conversational applications.</description>   </skill>   <skill>     <name>retrieve-language-version-info</name>     <description>This skill teaches how to answer fact‑seeking QA by retrieving accurate language version information, covering techniques such as querying official documentation, using version‑lookup APIs, parsing release notes, and providing proper citations.</description>   </skill>   <skill>     <name>retrieve-technical-specifications</name>     <description>The retrieve-technical-specifications skill teaches how to answer fact‑seeking questions by locating and extracting precise technical data from manuals, datasheets, and product documentation. It covers effective query formulation, source identification, citation of specifications, and verification of accuracy to ensure reliable, concise answers.</description>   </skill>   <skill>     <name>lookup-technology-version-number</name>     <description>The lookup-technology-version-number skill teaches how to accurately answer fact‑seeking questions about software or hardware version numbers by constructing effective search queries, locating authoritative sources, and verifying timestamps. It covers techniques such as parsing release notes, using version‑specific API documentation, and cross‑checking multiple references to ensure precise, up‑to‑date answers.</description>   </skill>   <skill>     <name>software-version-retrieval</name>     <description>The software-version-retrieval skill teaches how to answer fact‑seeking questions about software versions by extracting and verifying version information from documentation, release notes, and APIs. It covers techniques such as pattern matching, semantic‑version parsing, source citation, and handling ambiguous or outdated references.</description>   </skill> </available_skills>",
      "inputSchema": {
        "jsonSchema": {
          "$schema": "https://json-schema.org/draft/2020-12/schema",
          "type": "object",
          "properties": {
            "name": {
              "description": "The skill identifier from available_skills (e.g., 'code-review' or 'category/helper')",
              "type": "string"
            }
          },
          "required": [
            "name"
          ],
          "additionalProperties": false
        }
      }
    }
  ],
  "metadata": {
    "uuid": "03ef5a74-0767-5811-9f11-5601f4868cd2"
  },
  "enabled_tools": [],
  "hf_split": "agent_skills"
}
```

[本条结构化检查记录](../records/nemotron_sft-opencode-v1.json)

## 接入统一数据的检查点

需核对任务/角色、监督字段、时间与相机、本体和动作单位。没有可恢复仿真快照、完整对象清单及共同起点执行证据时，不生成或宣称物理反事实。非机器人数据只作为各自任务数据，不伪造机器人状态和动作。
