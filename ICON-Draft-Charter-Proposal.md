# Intervention, Control, and Observability for Networked Autonomous Agents (ICON) Working Group Charter

* Area: Operations and Management (OPS)

* Status: Initial Draft Proposal for Discussion (No ICON Working Group currently exists)

* Mailing List: icon@ietf.org

## Background and Motivation

Autonomous agents can construct multi-step workflows across heterogeneous, multi-vendor environments. In managed operational
infrastructures - most notably network operations and security operation environments - multi-vendor tooling, strict reliability
requirements, and clear operator accountability make ad-hoc governance untenable. Yet these workflows may be long-running and
complex, rendering static AI guardrails (such as input/output filtering and static boundary alignment) insufficient for high-risk
actions. Users and providers of AI systems require automated oversight that can monitor observable agent behavior, execution state,
and outcomes at machine speed. When an autonomous agent drifts from its intended goal, exceeds guardrails, or triggers cascading
changes across tools and sub-agents, supervisors or human operators currently lack standardized interfaces to dynamically update
policy constraints or immediately suspend, redirect, or terminate agent execution.

Single-vendor SDKs and point-to-point adapters cannot solve governance across multi-vendor deployments where distinct organizations
or administrative domains deploy independently-developed agents against shared infrastructure and heterogeneous gateways. Without
standardized on-the-wire interoperability, every combination of agent runtime, supervisory controller, and enforcement gateway requires
custom integration, breaking consistent policy enforcement and deterministic runtime intervention. This requires interoperable
representations of agent execution behavior and operational state, together with intervention semantics that allow supervisors to
understand the scope and effects of supervisory intervention across heterogeneous components and management tools.

The ICON Working Group addresses these gaps by exploring representative operational use cases, deriving functional requirements,
and specifying modular solutions - reusing existing IETF protocols where possible - to characterize agent trajectory records, enable
continuous behavioral monitoring and evaluation, and standardize runtime intervention, control, and human oversight across both
network and service layers.

## Scope of Work

The ICON Working Group will specify interoperable architectures, data models, and protocol mechanisms to enable continuous observation,
on-demand policy enforcement, and runtime intervention for autonomous agents. Human operators and their organizations retain operational
accountability for managed infrastructure, while autonomous agents operate under bounded, delegated authority. Supervisory decisions may
be automated within established policies, with human oversight and approval required where appropriate. The scope focuses on the observable
behavior, attribution records, and supervisory interfaces of agents across trust and management boundaries - not the internal AI models,
training methodologies, or reasoning algorithms.

- Management and Trust Boundaries: A management boundary is crossed when agent execution, delegation, or tool invocations span distinct
  administrative domains. ICON covers operator supervision of managed, external, or unmanaged agents at mediating gateways, tool interfaces,
  and policy enforcement points, plus federated coordination across administrative domains under explicitly delegated, bounded authority.

- Non-Cooperative Agents and Control Security: ICON does not assume cooperative agents. For non-cooperative or compromised agents,
  observability and enforcement rely on out-of-band capture and control at gateways and enforcement planes - independent of the agent's
  mutable state - over strongly authenticated, integrity- and replay-protected control channels.

- Privacy and Anti-Surveillance: ICON governs autonomous agents on managed infrastructure, not human users or end-user communications.
  Per RFC 7258, specifications will enforce data minimization, scoping telemetry to agent identity, delegated authority, tool/resource
  actions, and policy decisions while excluding general human activity and payload content.

Specifically, the working group will address:

1. Architectural Framework: Defining the functional architecture, roles, supervisory and operational authority, enforcement responsibility,
intervention scope, threat models (including non-cooperative agents), and interactions between human operators, the Agent Supervisory Plane,
and the Agent Enforcement Plane. The architecture will distinguish automated supervisory decisions, human-in-the-loop approval,
human-on-the-loop supervision, and operational constraint enforcement across independently managed enforcement components. It will support
deployments spanning varying visibility, trust, and management boundaries - accommodating both directly instrumented managed agents, and
unmanaged or external agents where observation and enforcement occur at mediating gateways and tool interfaces - while ensuring that
supervisory observability, authorization-decision, and intervention records can be captured at those boundaries independently of the
supervised agent's mutable execution state.

2. Agent Observability Data Model: Defining the interoperable supervisory and attribution model required for runtime agent supervision.
Rather than duplicating or replacing existing telemetry pipelines, ICON specifies minimal IETF-standardized governance semantics and
profiles/bindings to correlate with frameworks such as OpenTelemetry and relevant IETF work. The model captures supervisory signals
missing from generic tracing - including declared objectives, execution trajectories, operational state, attribution provenance, behavioral
drift and uncertainty indicators, independent boundary observations, intervention authority, outcome confirmation, and per-action
authorization decision records (covering check attempts and results). This enables fine-grained attribution and traceability - linking
infrastructure changes to the responsible agent instance, delegated scope, authorization records, and triggering workflow step for real-time
evaluation and post-incident debugging while enforcing data minimization.

3. Dynamic Agent Policy Control Mechanisms: Specifying interoperable mechanisms to communicate, update, and enforce runtime operational
constraints during agent execution, including resource limits, permitted operational scope, attenuated capability bounds, approval
requirements, and behavioral guardrails. While these mechanisms will bind to and reuse existing IETF identity, authentication, and
authorization protocols (rather than defining new identity, authentication, or authorization mechanisms), they focus specifically on
runtime supervisory policy control and enforcement across enforcement points.

4. Runtime Intervention Mechanisms: Specifying interoperable signaling mechanisms allowing authorized supervisors or human operators to
pause, resume, constrain, redirect, or terminate agent execution, request checkpoints or recovery, and track intervention outcomes. Candidate
protocol interactions include policy decision/enforcement queries, dynamic constraint updates, and asynchronous intervention commands.
Intervention mechanisms will distinguish the targets, scope, and enforcement guarantees of operations across heterogeneous components,
including agent frameworks, execution environments, mediating gateways, and delegated interactions. Intervention signaling will accommodate
asynchronous, bounded-latency operation rather than assuming synchronous real-time control, distinguishing request receipt from confirmation
of whether and how an intervention took effect given the agent's current execution context. Recovery mechanisms will distinguish restoration
of agent execution state from compensating for previously executed operations, reusing existing management mechanisms wherever possible.

The working group will use representative operational use cases - primarily drawn from Network Operations and Security Operations - as demonstrating scenarios to derive requirements and validate interoperability, rather than as the boundary of the underlying machinery. The resulting mechanisms will be generic for autonomous agents in managed operational domains, without standardizing the use of AI within specific application domains.

## Out of Scope

To maintain a focused scope and avoid overlap with other standards efforts both within and external to the IETF, the ICON Working Group will not:

* Standardize internal AI/ML model architectures, training data, inference mechanisms, prompt engineering, or proprietary internal chain-of-thought reasoning formats.

* Enable unilateral supervisory intervention by an unauthorized external party into an agent operated by another entity without an explicit trust and delegation relationship.

* Support pervasive monitoring or surveillance of human users, employees, or end-user communications (RFC 7258).

* Replace existing agent communication and task management protocols (e.g., AGENTPROTO, A2A, or MCP), cooperative agent task lifecycle mechanisms, or agent
  discovery (e.g., DAWN) and naming mechanisms; ICON will focus on external supervisory control and intervention.

* Define underlying workload identity, authentication, or foundational cryptographic delegation primitives (e.g., WIMSE or OAuth).

* Define underlying network-layer telemetry, fault management, or service-assurance protocols (reusing existing mechanisms such as YANG-Push, IPFIX,
  and BMP for underlying network state correlation).

* Standardize post-hoc cross-domain compliance auditing formats (addressed by related Security/AUDIT efforts).

* Define the applicability of AI systems to specific environments (e.g., AI for Network Operations).

## Deliverables

The working group will produce the following initial deliverables:

1. Architecture for Intervention, Control, and Observability of Networked Autonomous Agents (Informational): Defines the operational gaps,
threat/failure modes (including non-cooperative agents and cross-boundary trust models), architectural components (Supervisory and Enforcement
Planes), and functional requirements for runtime agent oversight.

2. Agent Observability Data Model (Standards Track): Specifies a structured, privacy-preserving data model and event schema (along with
bindings/profiles for existing telemetry transports) for streaming continuous agent execution trajectories, state transitions, behavioral
drift signals, and the record of authorization decisions applying to each action (including the result of each check evaluated and whether
a check was attempted). To avoid duplicating Security Area work, this model will reuse or reference authorization-decision and audit record
schemas defined by AUDIT where applicable, focusing ICON's specification on real-time supervisory streaming and operational correlation.

3. Agent Control and Runtime Intervention Mechanisms (Standards Track): Specifies interoperable supervisory control and intervention semantics
for communicating operational constraints, suspending or resuming agent execution, terminating activities, requesting checkpoints or recovery,
and reporting intervention outcomes. The work will evaluate and reuse existing protocol mechanisms where possible, defining extensions or new
protocol elements only where interoperability gaps are demonstrated.

4. Operational, Privacy, and Security Considerations for Agent Oversight (Informational): Provides deployment guidance on human-on-the-loop
escalation, handling partial/in-flight downstream tool executions during intervention, preventing pervasive human monitoring, and securing
supervisory control channels against unauthorized invocation or spoofing.

## Coordination with Other Groups

ICON will coordinate closely with relevant IETF/IRTF groups and external communities to ensure alignment and prevent duplication:

* OPSAWG & NMOP: On operational requirements, network management integration, and alignment with using network management agents for intent-based network operation (such as AINETOPS).

* NETMOD & NETCONF: On interactions between agent enforcement planes and underlying network configuration/telemetry interfaces.

* AGENTPROTO & DAWN: On boundaries between general agent-to-agent messaging, discovery, and supervisory control.

* OAuth, WIMSE, SCITT, & AUDIT: On workload identity, delegated authorization scopes, transparency logs, and aligning runtime observability trajectories with post-hoc audit records.

* BPM: On agent benchmarking performance metrics, measurable verification criteria, and benchmarking methodologies for agent behavioral drift detection.

* Agentic AI Foundation (AAIF) (Observability & Traceability WG) & OpenTelemetry community: On defining IETF governance profiles/bindings and consuming or correlating with application-level
  telemetry schemas across general AI agent platforms.

* GSMA Open Telco Initiative: On telco-specific operational evaluation benchmarks, realistic failure scenarios, and safe deployment testing for autonomous agents in network environments.

## Proposed Milestones

* T + 4 months: Adopt Architecture document as a WG item.

* T + 6 months: Adopt initial drafts for the Agent Observability Data Model and the Agent Control and Runtime Intervention Mechanisms.

* T + 12 months: Submit Architecture document to the IESG for publication as Informational.

* T + 14 months: Adopt Operational and Security Considerations document as a WG item.

* T + 18 months: Submit Agent Observability Data Model to the IESG for publication as Proposed Standard.

* T + 22 months: Submit Agent Control and Runtime Intervention Mechanisms to the IESG for publication as Proposed Standard.

* T + 24 months: Submit Operational and Security Considerations document to the IESG for publication as Informational.
