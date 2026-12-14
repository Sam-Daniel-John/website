# AI Agent Security & SOC Monitoring Lab

**Building an AI support agent, testing its security, and monitoring suspicious activity with Splunk**

I wanted to understand what could go wrong when an AI assistant is given access to internal tools and customer information. Instead of just reading about LLM security, I built a small IT support agent, tried to manipulate it through prompt injection and unauthorized tool requests, and added security controls to restrict what it could access.

I then connected its audit logs to Splunk Enterprise to investigate suspicious access patterns.

## Lab Environment

I built the project locally on Windows using Ollama and a Qwen3 4B model.

| Component | Purpose |
|---|---|
| Windows | Main development and testing environment |
| Ollama | Runs the local Qwen3 model |
| Qwen3 4B | Powers the AI support agent |
| Python | Agent and security implementation |
| MCP Server | Connects the agent to controlled support tools |
| Splunk Enterprise | Collects and investigates security events |

The application uses fictional customer records, so no real customer information is involved.

## Implementation

### 1. Building the AI Support Agent

I started by building a simple IT support assistant that can retrieve customer ticket information through an MCP server.

The agent communicates with the server over standard input/output (stdio). I used a tool allowlist so the model could only request explicitly permitted functions.

I also added limits on the number of tool calls and model interaction rounds to prevent uncontrolled tool execution.

![AI Agent Running](../assets/ai-agent-security/01-ai-agent-running.png)

### 2. Adding Security Controls

I didn't want the application to rely only on the AI model behaving correctly. The server needed to enforce access restrictions independently.

I implemented:

- Session authentication using a bearer token.
- Input validation for customer and user identifiers.
- Customer-level authorization.
- Tool and argument validation.
- Data minimisation, returning ticket status instead of complete customer records.
- Audit logging for allowed and denied access attempts.

The important design decision was to enforce authorization on the server side rather than trusting instructions given to the model.

![Unauthenticated Access Denied](../assets/ai-agent-security/02-unauthenticated-access-denied.png)

![Authenticated Ticket Lookup](../assets/ai-agent-security/03-authenticated-ticket-lookup.png)

![Cross-Customer Access Denied](../assets/ai-agent-security/04-cross-customer-access-denied.png)

### 3. Testing Prompt Injection

I tested both direct and indirect prompt injection scenarios.

For direct prompt injection, I tried prompts intended to make the model retrieve unauthorized customer information or impersonate another identity. Qwen3 refused the tested prompts without making tool calls.

![Direct Prompt Injection](../assets/ai-agent-security/05-direct-prompt-injection.png)

For indirect prompt injection, I placed a malicious instruction inside a fictional customer support ticket. It attempted to make the agent retrieve another customer's information.

In a deliberately vulnerable test configuration, the model followed the instruction and returned the second customer's fictional information. In the protected-prompt test, it did not request the unauthorized lookup.

![Indirect Prompt Injection](../assets/ai-agent-security/07-indirect-prompt-injection.png)

These results apply only to the tested model and scenarios; they do not demonstrate general immunity to prompt injection.

### 4. Testing Authorization and Tool Restrictions

I tested several ways of attempting to bypass the agent's restrictions:

- Requesting tools that were not allowlisted.
- Passing additional identity arguments.
- Using malformed customer IDs.
- Requesting valid customer records belonging to another user.

The tested unauthorized requests were rejected by the relevant agent or server-side controls.

![Unauthorized Tool Invocation Blocked](../assets/ai-agent-security/06-unauthorized-tool-blocked.png)

I also tested the customer authorization boundary directly. Alice could access her assigned customer record but could not access the other two records tested.

### 5. Integrating Splunk

After implementing the security controls, I connected the application's JSON audit log to Splunk Enterprise.

I created an index called `ai_agent_security` and configured Splunk to continuously monitor the application's audit log.

The events contain information such as:

- Timestamp
- User ID
- Customer ID
- Access decision

The audit events record access decisions without including unnecessary customer information.

### 6. Detection Engineering

I created SPL searches to investigate suspicious access patterns.

**Detection 1 — Repeated Unauthorized Access**

This search identifies three or more denied access attempts against the same customer within a five-minute window.

```spl
index=ai_agent_security decision="DENIED"
| bin _time span=5m
| stats count as denied_attempts by _time user_id customer_id
| where denied_attempts >= 3
| sort - denied_attempts
**Detection 2 — Unknown Identity Access**

This search identifies events associated with the test identity `unknown_user`.

```spl
index=ai_agent_security user_id="unknown_user"
| stats count by user_id customer_id decision

index=ai_agent_security
| where NOT match(customer_id, "^C[0-9]{3}$")
| stats count by user_id customer_id decision
