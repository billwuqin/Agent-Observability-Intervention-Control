Intervention, Control, and Observability for Autonomous Agents (ICON) Working Group Charter

* Area: Operations and Management (OPS)

* Status: Initial Draft Proposal for Discussion (No ICON Working Group currently exists)

* Mailing List: icon@ietf.org

Background and Motivation

The growing deployment of Autonomous software agents for AI driven Network operation enables multi-step operational workflows across heterogeneous, multi-vendor environments, yet introduces non-deterministic behaviors that operate across multiple administrative or functional layers and risk operational errors, policy deviations, and security threats. To constrain agents within compliance boundaries, operators rely on AI guardrails - such as input/output filtering and static boundary alignment for high-risk actions.
However, as Autonomous agents execute long-running workflows across critical infrastructure, static pre-action guardrails prove insufficient. Operators lack automated oversight infrastructure capable of continuously monitoring agent logic and execution paths at machine speed. When an autonomous agent drifts from its intended goal, exceeds operational guardrails, or triggers cascading changes across tools and sub-agents, supervisors or human operators currently lack standardized interfaces to dynamically update policy constraints or immediately suspend, redirect, or terminate agent execution.

The ICON Working Group addresses these gaps by exploring use cases, deriving functional requirements, and specifying modular solutions - reusing existing IETF protocols where possible - to characterize agent trajectory records, enable continuous behavioral monitoring and evaluation, and standardize runtime intervention, control, and human oversight at both the network and service levels.


Scope of Work

The ICON Working Group will specify interoperable architectures, data models, and protocol mechanisms to enable continuous observation, on demand policy enforcement, and runtime intervention for autonomous agents acting on network or infrastructure state. While the human network operator (and their organization) remains strictly accountable for infrastructure state and agent actions, autonomous agents act as attributable entities operating under bounded, delegated authority. The scope focuses on the observable behavior, attribution records, and supervisory interfaces of agents across trust and management boundaries - not the internal AI models, training methodologies, or reasoning algorithms.
Specifically, the working group will address:
1. Architectural Framework: Defining the functional architecture, roles, authority precedence (where operational accountability and final authority terminate at human oversight) and interaction workflows between human oversight, the Agent Supervisory Plane (Policy Decision Points/supervisors), and the Agent Enforcement Plane. The architecture will support deployments across varying visibility and trust boundaries - accommodating both directly instrumented, managed agents and unmanaged or external agents where observation and enforcement occur strictly at mediating gateways and tool interfaces.
2. Agent Observability Data Model: Defining a transport-neutral, observability data model (e.g., defined in YANG or CDDL, expressible in JSON/YAML/CBOR) to represent agent execution trajectories, runtime behavioral metrics, causal event chains, and measurable anomaly/drift indicators. This model ensures fine-grained attribution and traceability - linking specific infrastructure changes to the responsible agent instance, delegated scope, and triggering workflow step for real-time evaluation and post-incident debugging.
3. Dynamic Agent Policy Control Mechanisms: Specifying policy control protocol mechanisms to dynamically push, update, and revoke operational policies, blast-radius constraints, behavioral guardrails, and authority precedence rules before and during agent task execution.
4. Runtime Intervention Mechanisms: Specifying latency-bounded signaling mechanisms allowing supervisors or human operators to pause, throttle, redirect, terminate, or trigger safe agent state recovery/rollback of active agent workflows when anomalies or policy violations are detected.

Out of Scope

To maintain a focused scope and avoid overlap with other standards efforts, the ICON Working Group will not:

* Standardize internal AI/ML model architectures, training data, inference mechanisms, prompt engineering, or proprietary internal chain-of-thought reasoning formats.

* Define general-purpose agent-to-agent communication protocols (e.g., AGENTPROTO, A2A, or MCP) or agent discovery and naming mechanisms.

* Define underlying workload identity, authentication, or foundational cryptographic delegation primitives (e.g., WIMSE or OAuth).

* Define underlying network-layer telemetry, fault management, or service-assurance protocols (reusing existing mechanisms such as YANG-Push, IPFIX,
  and BMP for underlying network state  correlation)

* Standardize post-hoc cross-domain compliance auditing formats (addressed by related Security/AUDIT efforts).

Deliverables

The working group will produce the following initial deliverables (existing individual Internet-Drafts such as draft-wnd-opsawg-icon-ps, draft-mcw-opsawg-icon-requirements, and draft-pei-opsawg-agentops-observability may serve as starting inputs, though listing them does not imply WG adoption):
1. Architecture for Agent Observability, Control, and Intervention (Informational): Defines the operational gaps, threat/failure modes, architectural components (Supervisory and Enforcement Planes), and functional requirements for runtime agent oversight.
2. Agent Behavioral Observability Data Model (Standards Track): Specifies a structured data model and event schema for streaming continuous agent execution trajectories, state transitions, and behavioral drift signals.
3. Agent Control and Runtime Intervention Protocol (Standards Track): Specifies application-layer protocol mechanisms and signaling semantics for dynamic guardrail policy updates, authority precedence enforcement, and runtime task intervention (suspend, resume, throttle, terminate, and recovery signaling). Evaluates and profiles existing transport/application mechanisms (e.g., RESTCONF, gRPC, HTTP/2+, CoAP, or telemetry streaming) before defining new protocol primitives.
4. Operational and Security Considerations for Agent Oversight (Informational): Provides deployment guidance on human-on-the-loop escalation, handling partial/in-flight downstream tool executions during intervention, and securing supervisory control channels.

Coordination with Other Groups

ICON will coordinate closely with relevant IETF/IRTF groups and external communities to ensure alignment and prevent duplication:

* OPSAWG & NMOP: On operational requirements, network management integration, and alignment with using network management agent for intent based network operation (such as AINETOPS).

* NETMOD & NETCONF: On interactions between agent enforcement planes and underlying network configuration/telemetry interfaces.

* AGENTPROTO & DAWN: On boundaries between general agent-to-agent messaging, discovery, and supervisory control.

* OAuth, WIMSE, SCITT, & AUDIT proponents: On workload identity, delegated authorization scopes, transparency logs, and aligning runtime observability trajectories with post-hoc audit records.

* BPM: On agent benchmarking performance metrics, measurable verification criteria, benchmarking methodologies for agent behavioral drift detection.

Proposed Milestones

* T + 4 months: Adopt Architecture document as a WG item.

* T + 6 months: Adopt initial drafts for the Agent Behavioral Observability Data Model and the Agent Control and Runtime Intervention Protocol.

* T + 12 months: Submit Architecture document to the IESG for publication as Informational.

* T + 14 months: Adopt Operational and Security Considerations document as a WG item.

* T + 18 months: Submit Agent Behavioral Observability Data Model to the IESG for publication as Proposed Standard.

* T + 22 months: Submit Agent Control and Runtime Intervention Protocol to the IESG for publication as Proposed Standard.

* T + 24 months: Submit Operational and Security Considerations document to the IESG for publication as Informational.
