# Name: ICON (Intervention, Control, and Observability for Networked Autonomous Agents)

## Description
Operators need to supervise autonomous agents across vendor and management boundaries. For example, if an agent is making a series of network changes and service starts to degrade, a supervisor needs to identify the execution, request a pause, and determine which actions are still in progress and which have already taken effect. These steps require shared information about execution state, operational constraints, and intervention outcomes. The intervention outcome should be observed independently of the supervised agent. Supervision applies where an operator governs managed, external, or unmanaged agents acting on infrastructure under its accountability, or across administrative domains with explicitly delegated authority - without assuming agent cooperation or enabling unilateral intervention by unauthorized external parties.

The BoF will assess whether to form an Operations and Management (OPS) working group to specify interoperable agent observability, policy control, and runtime intervention. The proposed charter covers an architecture, an observability data model, control and intervention mechanisms, and operational and security guidance. The proposed working group will derive requirements and validate interoperability using representative operational use cases - primarily drawn from network operations and security operations - while keeping the resulting observability, policy control, and intervention mechanisms Infrastructure- and operations- focused.

## Required Details

- Status: WG forming
- Responsible AD: Mahesh Jethanandani
- BOF proponents:

- Responsible AD: TBD

- BOF proponents:
    - Qin Wu <bill.wu@huawei.com>
    - Daniel King <d.king@lancaster.ac.uk>
    - Daniele Ceccarelli <dceccare@cisco.com>
    - Reza Rokui <rrokui@ciena.com>
    - Swamynathan B <swamynathan.b@nokia.com>
    - Parisa Foroughi <parisa.foroughi@nokia.com>
    - Cheng Zhou <zhouchengyjy@chinamobile.com>
    - Zhenqiang Li <lizhenqiang@chinamobile.com>
    - Luis M. Contreras <luismiguel.contrerasmurillo@telefonica.com>
    - Diego Lopez <diego.r.lopez@telefonica.com>
    - Hesham ElBakoury <helbakoury@gmail.com>
    - Justin D. Kintzele <jkintzele@jdieselny.com>
    - Giuseppe Fioccola <giuseppe.fioccola@huawei.com>
 
- Number of people expected to attend: 100

- Length of session (1 or usually 2 hours): 2 hours

- Conflicts (whole Areas and/or WGs)
    - Chair Conflicts: TBD
    - Technology Overlap: audit, nmop, opsawg, bpm, oauth, wimse, scitt, agentproto, dawn, ainetops
    - Key Participant Conflict: TBD

## Information for IAB/IESG

- Any protocols or practices that already exist in this space:
    - AAIF Observability&Traceability Working Group
        - https://github.com/aaif/wg-observability-and-traceability
    - Agent Control
        - https://github.com/agentcontrol/agent-control
    - A2H (agent to human) protocol
        - https://github.com/twilio-labs/Agent2Human
    - GSMA Open Telco Eval Suite (performance baselines)
        - https://github.com/gsma-labs/evals?googsrc=ai-uk


- Which (if any) modifications to existing protocols or practices are required:

    ICON will assess which execution events and state can already be represented, and where common
    conventions or extensions are needed for runtime supervision. The work will reuse existing IETF
    authentication and authorisation mechanisms for supervisory access and existing network management
    mechanisms for observing network state and applying or reversing configuration changes.

    Where authorization-decision records are carried in runtime supervisory telemetry, ICON will coordinate
    with AUDIT to reuse or reference their record schema rather than defining a competing audit
    format.

    Where required, ICON will define profiles, extensions, or new protocols only where interoperability
    gaps are demonstrated.

- Which (if any) entirely new protocols or practices are required:

    The gap to validate is whether an authorised supervisor can identify an agent execution, apply or
    update an operational constraint, request an intervention, and determine the outcome across
    independently developed implementations.

    This work will first agree the required semantics, including how to distinguish receipt of an intervention
    request from confirmation that it took effect. ICON will define profiles, extensions, or new protocol
    elements where the gap analysis demonstrates a need.

- Open source projects (if any) implementing this work:

    In order to identify the interoperability gap and make IETF developed building blocks reusable and
    implementable so that it is easy for the open source projects adopt and deploy, several of the proponents
    have already been working on IETF Hackathon open source projects to implement ICON requirements.
    We have already had some ongoing information exchange and co-ordination with these Hackathon projects
    on ICON mailing list in this space:

    - AgentOps observability and failure diagnosis prototype:
        - https://github.com/billwuqin/Agent-Observability-Intervention-Control/tree/main/Hackathon/IETF%20127/running%20code/agentops
    - Agent Control and Enforcement Plane:
        - https://github.com/billwuqin/Agent-Observability-Intervention-Control/tree/main/Hackathon/IETF%20127/running%20code/control_plane
    - Agent Control for 4K streaming session handover:
        - https://github.com/billwuqin/Agent-Observability-Intervention-Control/tree/main/Hackathon/IETF%20127/running%20code/ietf-icon-agent-handover
    - Agent control and uncertainty metadata:
        - https://github.com/c4tzzz/MARC

## Agenda

- TBD: Items, Internet-Drafts, speakers, timing
    - nn min BoF objective and proposed decision
    - nn min Operator use case, problem statement, and interoperability gaps
    - nn min Hackathon findings and what existing mechanisms provide
    - nn min Proposed charter, deliverables, and boundaries with related work
    - nn min Open discussion
    - nn min Consensus questions and participant commitments
    - nn min Closing remarks from chairs and ADs

## Links to the mailing list, draft charter if any (for WG-forming BoF), relevant Internet-Drafts, etc.

- Mailing List: https://mailarchive.ietf.org/arch/browse/icon/

- Draft charter: https://github.com/billwuqin/Agent-Observability-Intervention-Control/blob/main/ICON-Draft-Charter-Proposal.md

- Relevant Internet-Drafts:
    - Problem Statement:
        - https://datatracker.ietf.org/doc/draft-wnd-opsawg-icon-ps/
    - Requirements:
        - https://datatracker.ietf.org/doc/draft-mcw-opsawg-icon-requirements/
    - Gap Analysis:
        - https://datatracker.ietf.org/doc/draft-wnd-icon-gap-analysis/
    - Use Cases:
        - https://datatracker.ietf.org/doc/draft-king-icon-use-cases/
    - Solutions:
        - https://datatracker.ietf.org/doc/draft-contreras-bpm-ai-agent-benchmarking/
        - https://datatracker.ietf.org/doc/draft-pei-opsawg-agentops-observability/
        - https://datatracker.ietf.org/doc/draft-c4tz-marc/
    - Worked Example and ICON FAQ:
        - https://github.com/billwuqin/Agent-Observability-Intervention-Control/blob/main/README.md#worked-example-to-show-the-interoperability-gap-against-agentproto-audit-wimse-and-oauth
