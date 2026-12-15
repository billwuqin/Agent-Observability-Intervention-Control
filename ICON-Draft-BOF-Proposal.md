# Name: ICON (Intervention, Control, and Observability for Networked Autonomous Agents)
## Description
This is a placeholder in case the current charter discussions have not finalized.

Autonomous software agents run complex, multi-step workflows across multi-vendor environments where static guardrails fail. Supervisors lack standardized interfaces to monitor execution state or dynamically pause, redirect, or terminate drifting agents. The Agent Observability, Intervention and Control effort addresses these gaps by specifying interoperable protocol building blocks for agent trajectory records, continuous behavioral monitoring, and runtime control at network and service levels.

## Required Details
- Status: WG forming
- Responsible AD: TBD
- BOF proponents:

   - Qin Wu <billwu@huawei.com>
   - Giuseppe Fioccola <giuseppe.fioccola@huawei.com>
   - Daniele Ceccarelli <dceccare@cisco.com>
   - Daniel King <d.king@lancaster.ac.uk>
   - Reza Rokui <rrokui@ciena.com>
   - Swamynathan B <swaminathan.b@nokia.com>
   - Zhenqiang Li <lizhenqiang@chinamobile.com>
   - Luis M. Contreras <luismiguel.contrerasmurillo@telefonica.com>
   - Cheng Zhou <zhouchengyjy@chinamobile.com>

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

  This effort is expected to specify interoperable data models and protocol mechanisms enabling
  continuous observation, on-demand policy enforcement, and runtime intervention for autonomous
  agents. The work will evaluate and reuse existing protocol mechanisms, such as OpenTelemetry,
  GenAI/Agent semantic conventions, agent communication protocols, and policy engines,
  where possible, defining profiles, extensions, or new protocol elements only where
  interoperability gaps are demonstrated.

- Which (if any) entirely new protocols or practices are required:

  New protocol elements or practices will be introduced only where specific gaps are demonstrated,
  particularly regarding active and synchronous runtime control of autonomous agents, which
  current passive observability tools do not natively support. The definition of an Agent Control
  and Runtime Intervention Protocol can be considered to provide a trustworthy and reliable interface
  for agent systems operating in network management or critical infrastructure.

- Open source projects (if any) implementing this work:

  In order to identify the interoperability gap and make IETF developed building blocks reusable and
  implementable so that it is easy for the open source projects adopt and deploy, several of the proponents
  have already been working on IETF Hackathon open source projects to implement ICON requirements.
  We have already had some ongoing information exchange and co-ordination with these Hakcathon projects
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
- Or a URL
## Links to the mailing list, draft charter if any (for WG-forming BoF), relevant Internet-Drafts, etc.
- Mailing List: https://mailarchive.ietf.org/arch/browse/icon/
- Draft charter: https://github.com/billwuqin/Agent-Observability-Intervention-Control/blob/main/ICON-Draft-Charter-Proposal.md
- Relevant Internet-Drafts:
   - Problem Statement:
       - https://datatracker.ietf.org/doc/draft-wnd-opsawg-icon-ps/
   - Requirements:
       - https://datatracker.ietf.org/doc/draft-mcw-opsawg-icon-requirements/
   - Gap Analysis:
       - https://datatracker.ietf.org/doc/draft-wnd-opsawg-icon-ps/
   - Use Cases:
       - https://datatracker.ietf.org/doc/draft-king-icon-use-cases/
   - Solutions:
       - https://datatracker.ietf.org/doc/draft-contreras-bpm-ai-agent-benchmarking/
       - https://datatracker.ietf.org/doc/draft-pei-opsawg-agentops-observability/
       - https://datatracker.ietf.org/doc/draft-c4tz-marc/
