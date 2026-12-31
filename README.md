# ICON FAQ (Published: 2025-Nov | Updated: 2026-Dec)

## What is ICON:

ICON focuses on addressing non deterministic behaivior exhibiting by AI Agent,
-	It is built on top of continuous observability of AI agent behavior;

-	Introduce the ability of human operators to intervene on demand when an agent goes wrong (e.g., task suspension, rollback to a last known safe state, or termination),

-	Enable the control of what an agent is permitted to do before and during action execution.

## Who are the Consumers of ICON related technologies?

a. Network Operators:

  * Autonomous Network Operations (AIOps)

	- Preventing catastrophic actions
      * e.g., block unauthorized or high-risk configuration changes

    - Enforcing operational policies
      * e.g., stays within strict engineering safety limits before executing commands

  * Customer-Facing & Internal AI Assistants

    - Customer service bots
      * Prevent support chatbots from hallucinating billing policies, promising unauthorized plan discounts, or leaking subscriber data.

    - Technician copilots
      * Verify factual accuracy of network maintainance manual from AI assistant

  * Enterprise B2B Offerings (Telco-as-a-Platform)

	- Network-level AI security
      * Integrate into enterprise cloud and private 5G offerings to inspect AI traffic, block prompt injections, and filter sensitive data

	- Sovereign AI compliance
      * Help local businesses comply with national data privacy and AI safety regulations

b. Industry Verticals

 * Financial Services & Banking
   - e.g., Ensure customer-facing chatbots do not give unauthorized investment advice, leak account details, or violate strict compliance laws.

 * Healthcare & Life Sciences
   - e.g., Protect patient data (HIPAA compliance) and prevent AI tools from offering unsafe medical diagnoses.

 * Customer Support & E-Commerce
   - e.g., Stop chatbots from making unauthorized refund promises, using offensive language, or discussing competitors.

 * Enterprise SaaS & Software Vendors
   - e.g.,Ensure their product behaves reliably and safely for their business customers

 * Government & Legal Sectors
   - e.g.,Prevent confidential case data from leaking into public AI models and to verify factual accuracy.

c. Technial and Governance Teams

 * AI / Machine Learning Engineers
   - e.g.,Prevent large language models (LLMs) from hallucinating, going off-topic, or producing broken output formats

 * Cybersecurity & AppSec Teams
   - e.g.,Block prompt injections, jailbreaks, and adversarial attacks

 * Data Privacy & Compliance Officers
   - e.g., Automatically detect and redact Personally Identifiable Information (PII), financial data, or trade secrets from user prompts and AI responses

 * Chief Information Security Officers (CISOs) & Risk Leaders
   - e.g., Enforce company-wide AI policies and maintain audit trails for regulators

## Why ICON?

As Agentic AI systems are increasingly integrated into
autonomous workflows and critical infrastructure, traditional AI guardrails with static
measures are proving insufficient for the full operational lifecycle of Autonomous Agents,
e.g.,

   *  Unable to detect, interrupt, and rollover from unanticipated
      behaviors;

   *  Unable to provide continuous monitoring of an AI system's internal
      logic or its long-running execution paths that match the speed and
      scale of the autonomous Agent applications, e.g., agent
      failure or security risk is hard to detect and control.

   *  When a violation related to input/output filter is suspected,
      there are currently no standardized interoperable protocols for
      agent intervention and control mechanisms.

   *  In non-deterministic environments, the lack of human oversight and
      human-AI semantic intent exchange hinder timely risk mitigation
      and state recovery during boundary violations by autonmous agents.

## What are the Expected ICON Deliverables?

ICON focuses on defining generic building blocks including:

  * Architecture for Agent Observability, Intervention and Control and Human Oversight

  * Agent observability Data model (Not YANG based)

  * Agent intervention protocol  (Policy based Application Protocol)

  * and Agent control protocol (Policy based Application protocol)

which can be applied to various different use cases, not limited to network management cases.
which is similar to what AUDIT did. 

## What are Key Applications of ICON Related Technologies

- AI guardrail Application

- Agent Drift Detection Application

- Quality Gate Application

- Agent Benchmarking and Application

- Human Oversight Application

## Pointers to Relevant Work (I-Ds, Draft Charter, Side meeting materials)

I-Ds:

  * ICON Problem Statement: draft-wnd-opsawg-icon-ps

  * ICON Requirement: draft-mcw-opsawg-icon-requirements

  * ICON Solution Related: draft-pei-opsawg-agentops-observability

Draft charter:

  * https://github.com/billwuqin/Agent-Observability-Intervention-Control/blob/main/ICON-Work-Description.md

Side Meeting Materials:

  * https://github.com/billwuqin/Agent-Observability-Intervention-Control/tree/main/presentation


## Do We have a Dedicated Mailing List for ICON?

Yes, A Dedicated Mailing List has been created for "Agent Observability, Intervention and Control"

The current discussion is on the ICON mailing list <icon@ietf.org>

## What is Human oversight/ Human on the Loop?

The practice of delegating authority to autonomous agents with guardaril policies or constraints and keeping humans away from being actively
involved in continuously monitoring of Autonomous agents and provide on demand intervention
or control on the Autonmous Agents if needed. This practice prevent Humans suffering from alert fatigue if forced to watch every routine step.
In the agent trajectory management, it ensures that Autonomous Agents do not go off the rails, violate safety protocols, or waste resources.
It transforms a fully autonomous "black box" into a controllable and collaborative system.

## Human on the Loop vs Human in the Loop

Note that ICON focuses on ***Human on the loop***.
Human-on-the-Loop (HOTL) allows an agent to act autonomously while a human monitors the trajectory and intervenes or control only when
necessary whereas Human-in-the-Loop (HITL) requires explicit human approval before an agent can execute an action or the next action. 

| Difference | HOTL(Human On the Loop)  | HITL (Human in the Loop) | 
|---|---|---|
|Workflow|Asynchronous / Non-Blocking The agent executes independently unless a human steps in|Synchronous / Blocking The Agent execution highly depends on Human Approval|
|Primary Human Role|Supervisor — Monitors live telemetry, handles exceptions, and triggers overrides|Gatekeeper & Approver — Validates each decision or actions|
|Speed&Scalability|High throughput; allows multi-agent workflows to run continuously at machine speed|scales poorly if humans must approve routine steps|
|Delegation Model|Bounded delegation — Authority is pre-delegated with Guardrail policies|Real time continous delegation — Authority is granted per action or short-lived task|

## How is ICON different from Traditonal AI Guardrail?

 Traditional AI guardrails operate at fixed transition points — filtering prompts at the LLM input, validating responses at the LLM
 output, and checking static rules before a tool call. They assume dangerous behaviors can be predicted upfront and blocked with
 static policies.

 ICON governance plane can be break down into Agent Supervisory Plane and Agent Enforcement Plane. The ICON Enforcement Plane
 as policy enforcement point embeds those AI guardrails for fast, local rejection of obvious violations, while adding dynamic
 governance capabilities that static guardrails lack but not limited to:

 * Agent Intervention Signaling

 * Agent Control Signaling

 * Dynamic run time policy adding, deleting, update:
   The Agent Supervisory plane as policy decision point allows dynamic run time policy rules adding, deleting, update based on
   Evaluation results of Agent Observability Data.
 
 * Runtime Intervention:
   The Enforcement Plane listens to live Control and Intervention Signals from the Supervisory Plane—allowing a human operator or the supervisory
   plane to pause, throttle, redirect, or trigger a post-execution rollback mid-workflow when continuous observability detects goal drift.

 * Delegation & Precedence Enforcement:
   When multiple agents collaborate across domains, the Enforcement Plane resolves policy conflicts, enforces authority precedence
   (ensuring a human operator or supervisory policy preempts a sub-agent), and validates delegated scope bounds.
 
 * Distributed Concurrency & Resource Locking:
   The Enforcement Plane prevents multiple autonomous agents from executing conflicting changes on the same shared resource simultaneously.

## Traditional Network OAM vs ICON Observability

Just as OAM was created to give human operators visibility into black-box packet forwarding, ICON Observability was created to give human
supervisors visibility into non-deterministic AI agents.

OAM can tell you a BGP session dropped or latency spiked after an agent ran a tool, but it cannot explain why the agent chose that tool or
whether the agent was uncertain when it acted.

| Dimension | Traditional Network OAM  | ICON Observability | 
|---|---|---|
|Target Subject|Network data/control planes (routers, links, flows, packets)|Autonomous agents (LLMs, reasoning loops, tool invocations, multi-agent pipelines)|
|Telemetry|Packet loss, transit delay, jitter, hop-by-hop path traces, interface counters|Execution trajectories, decision logic, tool call logs, capability/confidence scores, policy adherence|
|Key Mechanism|IOAM headers, active/passive probes, SNMP/NETCONF/YANG telemetry|Extended OpenTelemetry (OTel) traces/metrics, audit logs, and decision records (like MARC-Core)|
|Primary Goal|Detect network faults, verify forwarding paths, and maintain data-plane resilience|Detect agent hallucinations/drift, establish accountability, and trigger safe intervention or rollback|

## Network Behavior Data vs Agent Behavior Data

Network Behavior Data describes how the network is performing and reacting, while Agent Behavior Data describes how the AI agent is reasoning, interacting, and acting upon that network.

| Dimension | Network Behavior Data | Agent Behavior Data |
|---|---|---|
|Primary Subject|The Network Infrastructure (routers, switches, links, protocols, and traffic flows)|The AI Agent (and its sub-agents, tools, and supervisory plane)|
|Data Examples|Interface counters, packet loss, and latency;BGP/IGP routing table states and convergence events;Syslog alarms, SNMP traps, and flow records (IPFIX);Device CPU/memory utilization and YANG operational state|Reasoning steps & Chain-of-Thought trajectories;Tool/API/RPC call sequences and parameters;Authorization checks, scopes, and human escalations;Goal drift, retry loops, and token/resource consumption|
|Measurement Method|Traditional IETF OPS Telemetry (YANG Push, gNMI, IPFIX, BMP, Syslog)|ICON Supervision & Observability Layer (agent telemetry, decision logs, intervention hooks)|
|Observation Point|Operational & Forwarding State: Tracks real-time physical/logical state and post-change effects on live traffic|Cognitive & Control Lifecycle: Tracks intent formation before execution, authorization at execution, and verification after execution|

Take BGP Flapping as an example, during an automated remediation workflow, both data streams occur simultaneously on different planes:
1. Network Behavior Data (Trigger): Router A emits a BGP session down syslog, and IPFIX shows traffic blackholing on interface et-0/0/1.
2. Agent Behavior Data (Cognition & Action): The agent ingests the syslog, forms a hypothesis ("interface flap due to optical degradation"), calls get-interface-optics, proposes a disable-interface RPC, receives a permit decision from NACM/PDP, and executes the RPC.
3. Network Behavior Data (Outcome): Router A's interface state transitions to admin-down, IGP reconverges within 200 ms, and packet loss drops to zero.

## Inference Serving Telemetry vs ICON Observability

Agent observability monitors the the autonomous agent making decisions, while inference-serving telemetry monitors the workload (the production AI models and infrastructure being managed or called).
Separating agent observability related metrics (how healthy the agent is) from inference serving telemetry (how healthy the managed AI data center is) allows supervisors to distinguish an unhealthy agent from a degraded network/compute environment.

|Dimension|Inference Serving Telemetry|ICON Observability|
|---|---|---|
|Target Subject|The model-serving infrastructure (vLLM, Triton, GPU clusters, AI fabric)|The autonomous agent itself (reasoning loops, planning steps, tool execution)|
|Core Purpose|Detect cluster congestion, KV-cache exhaustion, GPU bottlenecks, and degraded user SLA|Detect agent hallucinations, reasoning stalls, token-burn loops, and slow remediation decisions|
|Meaning of TTFT / TPOT|How fast the managed production model responds to end-user inference requests|How fast the agent's own LLM brain generates its next thought or tool call|
|Key Unique Metrics|KV-cache hit/eviction rate, batch size, request queue depth, NVLink/RoCEv2 packet drops|Tool call latency, step-to-step trajectory duration, retry/rollback rate, reasoning token cost|

Suppose a network incident occurs at t = 0s:
1. The agent receives an alert and 20,000 tokens of router logs.
2. Agent TTFT = 1.8s: The agent takes 1.8 seconds to process the logs and start generating its response.
3. Agent TPOT = 30ms (for 200 tokens): The agent takes 200 × 30ms = 6.0s to finish writing its reasoning and tool-call arguments (drain_node(node_42)).
4. Total Agent Reasoning Latency = 7.8s before the tool is even invoked.
Here, TTFT and TPOT directly measure how fast the agent thinks, independent of whatever system the agent is managing.

## How Cedar and Rego are related to ICON Policy Control Component?

Policies are written in a programming language, such as Rego or Cedar. Cedar and OPA Rego act as concrete Policy Decision Points (PDPs) that fulfill the runtime control, guardrail, and authorization requirements defined in the IETF ICON architecture. ICON architecture doesn't mandate a specific policy language.

* Agent Enforcement Plane (Policy Enforcement & Decision): ICON separates agent supervision into an Agent Supervisory Plane and an Agent Enforcement Plane. Before an autonomous agent executes a tool call , an agent gateway intercepts the action and queries a policy engine (Cedar or OPA Rego) to evaluate whether the action is permitted.

* Agent Execution Guardrails & Risk Control: ICON mandates deterministic boundaries to constrain agent behavior before configurations or parameters are applied to a network. Cedar and OPA Rego evaluate these constraints—such as blocking high-risk CLI commands, restricting BGP changes during maintenance windows, or enforcing parameter bounds—in sub-millisecond timeframes.

* Authorization & Access Control: Autonomous agents often act on behalf of human operators or collaborate across service and network layers. Policy engines verify scoped permissions (Principal = Agent, Action = Tool/API, Resource = Network Device/Config) to enforce least-privilege access.

* Policy Precedence & Conflict Resolution: ICON requires clear rules when multiple operational, safety, or human-override policies collide. Cedar provides built-in forbid-overrides-permit semantics out of the box, while OPA allows custom conflict-resolution rules over JSON state.

* Observability & Accountability Trails: ICON requires logging execution trajectories and decision logic. Both OPA (via Decision Logs) and Cedar produce structured evaluation traces showing exactly which policy rule allowed, denied, or triggered a human escalation.

## How Agent Execution Trajectory and Memory are related to ICON Observability Component?

An agent's execution trajectory is the raw, step-by-step log of what happened during a single task, while the agent memory is the accumulated knowledge extracted from those trajectories to guide future tasks.

* Trajectories drive Observability & Intervention: Operators inspect real-time execution trajectories to track agent reasoning, detect loops or policy drift, and trigger runtime circuit breakers before a bad tool call hits a live router (e.g.,executes an unintended, invalid, or dangerous configuration change directly on live network device).

* Memory Governance prevents Error Propagation: If an agent hallucinates or takes a suboptimal path during a trajectory, distilling that flawed run into long-term memory will poison future decisions. Governance requires validating or approving trajectories (e.g., via human-on-the-loop or a Network Digital Twin) before they are committed to persistent operational memory.

## NVIDIA OpenShell vs ICON Enforcement Plane

NVIDIA OpenShell fits directly into the Enforcement Plane of the IETF ICON framework—specifically as an OS- and network-level Policy Enforcement Point (PEP) for individual agent workloads—though it only covers a subset of ICON's broader governance requirements.

* Policy Enforcement Point (PEP). ICON requires the Enforcement Plane to translate abstract safety policies into concrete runtime guardrails. OpenShell's Supervisor and Policy Engine do exactly this at the infrastructure boundary—enforcing Linux Landlock filesystem rules, seccomp syscall filters, and L7 HTTP proxy rules (Allow/Deny) outside the agent's process space.

* Non-Bypassable Containment. ICON stipulates that autonomous agents must not be able to disable or circumvent their own oversight mechanisms. Because OpenShell isolates the agent inside a network-severed sandbox and mediates all egress via an external proxy, a prompt-injected agent cannot bypass policy enforcement or steal injected credentials.

* Telemetry Generation. The Enforcement Plane must emit structured operational data upward to the Supervisory Plane. OpenShell natively logs process executions, filesystem access, and proxy decisions, which can feed into an ICON observability pipeline.

## What has been observed through ICON Observability Component?

* Agent Behavior and Execution Paths:

Supervision systems track the patterns of reasoning, decision-making, and actions an autonomous agent takes to achieve a goal, ensuring it
stays within operational boundaries.

* Trajectory Records:

The system captures audit logs and trace information covering the agent's entire reasoning sequence, tool executions, knowledge retrieval,
and multi-agent collaborations.

* Performance and Behavioral Drift:

Monitoring evaluates agents in production environments to detect operational anomalies, performance degradation, or deviations from expected
behavior over time.

## What needs to be Controlled by ICON Controlled Component?

* Agent Execution Guardrails and Risk Control

* Authorization and Access Control

* Policy Precedence and Concurrency Control

* Resilience

## What needs to be Intervened by ICON Intervention Component?

* Runtime Execution Intervention

* Post-execution Rollback

* Escalation

* Correction

## Where ICON Enforcement plane is placed?

Where ICON Enforcement plan is place is implementation specific. One of options is to make ICON Enforcement plane place at the unfied
agent gateway. The unified agent gateway can be part of orchestration layer or network layer or network element layer
and sits on the request path between autonomous agents, LLM providers, LLM consumers
and external tool servers or MCP server and provide the folowing capabilties:

* Provide consistent centralized policy enforcement

* Provide unified HOTL Agent Observability

* Execute cascading kill switches

## Worked example to show the interoperability gap against AgentProto, AUDIT, WIMSE, and OAuth

Worked Example Note: The example should show what ICON observes, what ICON can stop or roll back, and what the other efforts already cover.

Operators need to supervise autonomous agents executing multi-step workflows across vendor and management boundaries. For example, suppose an
agent is making a series of network configuration changes and service begins to degrade: WIMSE and OAuth authenticate the workload and authorize
its initial delegated token scope, AgentProto carries cooperative task messages, and AUDIT logs compliance records for post-hoc review - yet none
of these mechanisms evaluate runtime behavioral drift or provide out-of-band supervisory intervention while valid-token task message exchange
calls remain in flight. 

Using ICON, a supervisor independently observes execution trajectories, operational constraints, and per-action authorization records at mediating
gateways; issues an out-of-band pause or constraint update to stop further changes; independently verifies which actions are still in progress
versus already applied; and triggers execution checkpoint restoration alongside network-layer compensating rollback (e.g., via NETCONF) for
changes that have already taken effect.

In this scenario, four independently developed components must interoperate across vendor boundaries: an Operator Supervisor, a Mediating Gateway
(PEP), a Vendor Agent Runtime, and a Network Controller. While WIMSE/OAuth, AgentProto, and AUDIT handle identity, peer task messaging, and post-hoc
logs respectively, none define the wire exchanges needed for the Gateway to stream boundary-captured trajectories and per-action authorization checks to the
Supervisor, or for the Supervisor to send asynchronous PAUSE/CONSTRAIN/ROLLBACK commands and receive receipt-versus-effect confirmations across
the Gateway, Agent, and Controller.

~~~~
+----------+   +------------+   +---------+   +----------------------+
|Supervisor|   | Mediating  |   |  Agent  |   |  Rollback Orch. &    |
|  (ICON)  |   |Gateway(PEP)|   | Runtime |   |  Network Controller  |
+----+-----+   +------+-----+   +----+----+   +----------+-----------+
     |                |              |                   |
     |                | <-- [WIMSE / OAuth] -----------> |
     |                | (1) Workload identity & token    |
     |                |     delegation scope established |
     |                |              |                   |
     |                |              | <-- [AGENTPROTO]  |
     |                |              | (2) Cooperative   |
     |                |              |   task messaging  |
     |                |              |                   |
     |                | <- Tool 1 ---+                   |
     |                | -- Config Change 1 ------------> |
     | <--[ICON Obs]--+              |                   |
     | (3) Trajectory,| -- [AUDIT] -> (Post-Hoc Log)     |
     |   drift & authz| <- Tool 2 ---+                   |
     |   check results| -- Config Change 2 ------------> |
     |                |              |                   |
     | <======= Telemetry: Service Degradation ========= |
     |                |              |                   |
     | --[ICON Ctrl]->|              |                   |
     | (4) Out-of-band| <- Tool 3 ---+                   |
     | Pause/Constrain| -- Rejected (Blocked by PEP)     |
     |                |              |                   |
     | <--[ICON Obs]--+              |                   |
     | (5) Independent|              |                   |
     | outcome status:|              |                   |
     | - Tool 1,2:Done|              |                   |
     | - Tool 3:Stop'd|              |                   |
     |                |              |                   |
     | --[ICON Ctrl]->| -- Checkpoint Restore ---------> |  <-- (A) Agent State
     | (6) Trigger    |              |                   |
     |  Rollback &    |              |                   |
     |  Recovery -----+--------------+-----------------> |  <-- (B) Network State:
     |                |              |  Execute NETCONF  |          Compensating NETCONF
     |                |              |  Rollback         |          Rollback executes here
     | <==============+==============+================== |
     | (7) Verify Service & Operational State Restoration|  <-- (C) Closed-Loop Check

(1) Identity and delegated authorization binding
(2) AgentProto dialog/lifecycle management
(3) ICON observation and AUDIT evidence correlation
(4) Out-of-band pause/constraint enforced at the boundary
(5) Command acceptance versus network-effect status
(6) Agent-state recovery and network rollback/compensation
(7) Independent service and configuration-state verification
~~~~

## Hackathon Implementations

- [AgentOps observability and failure diagnosis prototype](<Hackathon/IETF 127/running code/agentops/README.md>): runtime measurements, normalized trajectories, anomaly detection,
   evidence-based  attribution, reproducible scenarios and tests.
- [Agent Control and Enforcement Plane](<Hackathon/IETF 127/running code/control_plane/README.md>): the component that decides whether a proposed network mutation is permitted or refused
- [A2H (agent to human) protocol](https://github.com/twilio-labs/Agent2Human): Agent to Human communication protocol for multi-channel approvals
- [Agent Control](https://github.com/agentcontrol/agent-control):Enforce runtime guardrails through a centralized control layer; Evaluates inputs and outputs against configurable rules to
  block prompt injections, PII leakage, and other risks without changing your agent’s code
- [MARC](https://github.com/c4tzzz/MARC): a lightweight, machine-readable format for a host controller to assert what action it selected at a decision point, what uncertainty drove that
  choice, and what should happen next
- [Agent Control for 4K streaming session handover](https://github.com/billwuqin/Agent-Observability-Intervention-Control/tree/main/Hackathon/IETF%20127/running%20code/ietf-icon-agent-handover):
  Showcase  policy-driven observability, automated refusal of unsafe actions, and Test human-in-the-loop rollback and recovery controls
