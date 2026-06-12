# 1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE

Date: 2026-06-13

## Stage Identity

```text
package_code=1001_XIAOJIAO_STATE_DRIVEN_INTELLIGENCE_ENGINE_PACKAGE
stage_code=1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE
stage_name=Work State Manager And Composer Rule Fixture
stage_type=fixture_rule_proof_only
final_status_target=XIAOJIAO_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE_PASS
runtime_change_allowed=false
ui_implementation_allowed=false
provider_model_call_allowed=false
```

## Purpose

Prove the first 1001A contract behavior with fixture-only state transitions and Composer outputs:

```text
open workbench -> 0 token -> today work appears
confirm draft -> 0 token -> work object state becomes confirmed
"today's work" -> 0 token -> Composer outputs today's work surface
pending draft -> 0 token -> structured suggestion attaches to the work object
```

This stage does not implement a real Work State Manager, real Composer, Suggestion Engine, UI, backend route, provider/model call, database write, memory write, Feishu write, formal export, or classroom student runtime.

## Source Gate

This stage follows the accepted 1001A review decision:

```text
decision=ACCEPT_WITH_PACKAGE_STRUCTURE_CAVEAT
next_stage=1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE_PENDING_REVIEW
```

Source files:

- `docs/foundation/xiaojiao_state_driven_intelligence_engine_contract_1001A.md`
- `docs/foundation/xiaojiao_state_driven_intelligence_engine_contract_1001A.json`
- `docs/audit/xiaojiao_state_driven_intelligence_engine_contract_1001A_review_decision.md`
- `docs/audit/xiaojiao_state_driven_intelligence_engine_contract_1001A_review_decision.json`

## Fixture Scope

1001B defines a static fixture at:

```text
samples/xiaojiao_work_state_manager_and_composer_rule_fixture_1001B/work_state_composer_rule_fixture_1001B.json
```

The fixture contains:

```text
teacher_profile
temporal_state
initial_work_state
rules
scenarios
expected_composer_outputs
audit_trace_expectations
```

## Required Scenario Proofs

### 1. Open Workbench

Input:

```text
event=open_workbench
```

Expected:

```text
intent=view_today
model_call_required=false
token_cost=0
primary_surface=today_work_items
current_work_object=lesson_G4_A2_L003
```

### 2. Confirm Draft

Input:

```text
event=confirm_draft
work_object=lesson_G4_A2_L003
```

Expected:

```text
intent=confirm_current
model_call_required=false
token_cost=0
lesson_G4_A2_L003.draft_status=confirmed
work_log adds draft_confirmed event
```

### 3. Ask Today's Work

Input:

```text
teacher_text=今天要做什么
```

Expected:

```text
intent=view_today
model_call_required=false
token_cost=0
Composer returns today_sequence view
```

### 4. Pending Draft Suggestion

Input:

```text
state contains lesson draft pending confirmation
```

Expected:

```text
Suggestion Engine emits structured_suggestion
suggestion attaches to lesson_G4_A2_L003
model_call_required=false
token_cost=0
```

## Composer Output Boundary

Composer output must be a view model, not teacher-facing page implementation.

Allowed output:

```json
{
  "layout": "today_sequence",
  "primary": "today_work_items",
  "current_work_object": "lesson_G4_A2_L003",
  "supporting": ["week_strip", "plan_summary"],
  "agent_notes": [
    {
      "source": "structured_suggestion",
      "attach_to": "lesson_G4_A2_L003"
    }
  ]
}
```

Forbidden:

```text
HTML page
CSS visual mock
production frontend route
provider/model prompt
database persistence
memory persistence
Feishu writeback
```

## Cost Proof Contract

Every scenario in this stage must assert:

```text
model_call_required=false
provider_called=false
token_cost=0
llm_escalation=false
```

Any scenario requiring LLM must be represented only as a deferred boundary, not executed in 1001B.

## Teacher-Facing Language Boundary

Fixture view labels may include concise work-object names such as:

```text
今天
今天要处理的课
这节课的设计
本周安排
```

Fixture view labels must not expose:

```text
主焦点
辅助对象
工作记录
状态
composer
payload
fixture
sufficiency gate
Jarvis
```

## Hard Boundaries

```json
{
  "runtime_change_allowed": false,
  "ui_implementation_allowed": false,
  "real_frontend_modification_allowed": false,
  "provider_model_call_allowed": false,
  "database_write_allowed": false,
  "memory_write_allowed": false,
  "feishu_write_allowed": false,
  "formal_export_allowed": false,
  "classroom_student_runtime_allowed": false,
  "enter_1000F_allowed": false,
  "enter_1001C_allowed": false,
  "old_sealed_stage_modification_allowed": false,
  "full_repo_blind_rename_allowed": false
}
```

## Validation Requirements

- required source gate files exist
- accepted 1001A review decision exists
- fixture contains the four required scenarios
- every required scenario has `model_call_required=false`, `provider_called=false`, `llm_escalation=false`, and `token_cost=0`
- Composer output exists for every required scenario
- pending draft suggestion is `structured_suggestion`
- no production UI, runtime, provider/model, database, memory, Feishu, formal export, 1000F, or 1001C work is performed
- manifest and ZIP are aligned
- validator supports no-arg and `--root .`

## Next Stage

```text
next_stage=1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PENDING_REVIEW
```
