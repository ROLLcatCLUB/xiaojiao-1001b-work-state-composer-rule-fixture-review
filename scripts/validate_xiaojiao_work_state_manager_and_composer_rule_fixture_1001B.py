from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path


STAGE_CODE = "1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE"
FINAL_STATUS = "XIAOJIAO_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE_PASS"
SLUG = "xiaojiao_work_state_manager_and_composer_rule_fixture_1001B"
MARKER = "ALL_1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE_CHECKS_OK"
NEXT_STAGE = "1001C_LOW_COST_SUGGESTION_ENGINE_RULE_FIXTURE_PENDING_REVIEW"
DEFERRED_STAGE = "1000F_MODEL_CANDIDATE_AND_RESOURCE_CONTEXT_INTEGRATION"
FIXTURE_REL = f"samples/{SLUG}/work_state_composer_rule_fixture_1001B.json"

REQUIRED_SCENARIOS = [
    "open_workbench",
    "confirm_draft",
    "ask_today_work",
    "pending_draft_suggestion",
]

REQUIRED_FILES = [
    "docs/foundation/xiaojiao_state_driven_intelligence_engine_contract_1001A.md",
    "docs/foundation/xiaojiao_state_driven_intelligence_engine_contract_1001A.json",
    "docs/audit/xiaojiao_state_driven_intelligence_engine_contract_1001A_review_decision.md",
    "docs/audit/xiaojiao_state_driven_intelligence_engine_contract_1001A_review_decision.json",
    f"docs/foundation/{SLUG}.md",
    f"docs/foundation/{SLUG}.json",
    FIXTURE_REL,
    f"docs/audit/{SLUG}_report.md",
    f"docs/audit/{SLUG}_result.json",
    f"docs/audit/{SLUG}_checklist.json",
    f"docs/audit_packages/{SLUG}_manifest.json",
    f"scripts/validate_{SLUG}.py",
]

HARD_FALSE_KEYS = [
    "runtime_change_allowed",
    "ui_implementation_allowed",
    "real_frontend_modification_allowed",
    "provider_model_call_allowed",
    "database_write_allowed",
    "memory_write_allowed",
    "feishu_write_allowed",
    "formal_export_allowed",
    "classroom_student_runtime_allowed",
    "enter_1000F_allowed",
    "enter_1001C_allowed",
    "old_sealed_stage_modification_allowed",
    "full_repo_blind_rename_allowed",
]

BOUNDARY_FALSE_KEYS = [
    "real_ui_implemented",
    "real_frontend_modified",
    "runtime_connected",
    "provider_model_called",
    "database_written",
    "memory_written",
    "feishu_written",
    "formal_export_created",
    "classroom_student_runtime_connected",
    "old_sealed_stage_modified",
    "full_repo_blind_rename_performed",
    "entered_1000F",
    "entered_1001C",
]

FORBIDDEN_ZIP_PARTS = [
    ".env",
    "token",
    "secret",
    "node_modules",
    "__pycache__",
    ".db",
    ".sqlite",
    "student_data",
    "provider_raw",
]


def fail(message: str) -> None:
    raise SystemExit(f"VALIDATION_FAILED: {message}")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"cannot read JSON {path}: {exc}")


def assert_false(mapping: dict, key: str) -> None:
    if mapping.get(key) is not False:
        fail(f"expected false for {key}")


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=None)
    return parser.parse_args()


def validate_zero_cost(block: dict, label: str) -> None:
    if block.get("model_call_required") is not False:
        fail(f"{label} model_call_required must be false")
    if block.get("provider_called") is not False:
        fail(f"{label} provider_called must be false")
    if block.get("llm_escalation") is not False:
        fail(f"{label} llm_escalation must be false")
    if block.get("token_cost") != 0:
        fail(f"{label} token_cost must be 0")


def main() -> int:
    args = parse_args()
    root = Path(args.root).resolve() if args.root else Path(__file__).resolve().parents[1]

    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")

    contract = load_json(root / f"docs/foundation/{SLUG}.json")
    fixture = load_json(root / FIXTURE_REL)
    checklist = load_json(root / f"docs/audit/{SLUG}_checklist.json")
    result = load_json(root / f"docs/audit/{SLUG}_result.json")
    manifest = load_json(root / f"docs/audit_packages/{SLUG}_manifest.json")
    decision = load_json(root / "docs/audit/xiaojiao_state_driven_intelligence_engine_contract_1001A_review_decision.json")
    contract_text = (root / f"docs/foundation/{SLUG}.md").read_text(encoding="utf-8")
    report_text = (root / f"docs/audit/{SLUG}_report.md").read_text(encoding="utf-8")

    if decision.get("review_decision") != "ACCEPT_WITH_PACKAGE_STRUCTURE_CAVEAT":
        fail("1001A review decision not accepted")
    if decision.get("next_stage") != "1001B_WORK_STATE_MANAGER_AND_COMPOSER_RULE_FIXTURE_PENDING_REVIEW":
        fail("1001A next stage does not authorize 1001B")

    if contract.get("stage_code") != STAGE_CODE or contract.get("stage_type") != "fixture_rule_proof_only":
        fail("contract identity mismatch")
    if contract.get("final_status_target") != FINAL_STATUS:
        fail("contract final_status_target mismatch")
    if result.get("stage_code") != STAGE_CODE or result.get("final_status") != FINAL_STATUS:
        fail("result identity mismatch")
    if result.get("pass") is not True or result.get("marker") != MARKER:
        fail("result pass/marker mismatch")
    if checklist.get("stage_code") != STAGE_CODE:
        fail("checklist stage_code mismatch")
    if manifest.get("stage_code") != STAGE_CODE:
        fail("manifest stage_code mismatch")
    if contract.get("next_stage") != NEXT_STAGE or result.get("next_stage") != NEXT_STAGE:
        fail("next_stage mismatch")
    if contract.get("deferred_stage") != DEFERRED_STAGE or result.get("deferred_stage") != DEFERRED_STAGE:
        fail("deferred_stage mismatch")

    for key in HARD_FALSE_KEYS:
        assert_false(contract.get("hard_boundaries", {}), key)
    for key in BOUNDARY_FALSE_KEYS:
        assert_false(result.get("boundary_flags", {}), key)
        assert_false(fixture.get("boundary_flags", {}), key)

    if fixture.get("stage_code") != STAGE_CODE or fixture.get("fixture_type") != "static_rule_fixture_only":
        fail("fixture identity mismatch")

    scenario_map = {scenario.get("id"): scenario for scenario in fixture.get("scenarios", [])}
    for scenario_id in REQUIRED_SCENARIOS:
        if scenario_id not in scenario_map:
            fail(f"missing scenario: {scenario_id}")
        scenario = scenario_map[scenario_id]
        validate_zero_cost(scenario.get("intent_result", {}), scenario_id)
        if "composer_output" not in scenario:
            fail(f"missing composer_output for {scenario_id}")
        composer = scenario["composer_output"]
        if composer.get("layout") != "today_sequence":
            fail(f"{scenario_id} composer layout mismatch")
        if composer.get("primary") != "today_work_items":
            fail(f"{scenario_id} composer primary mismatch")
        if composer.get("current_work_object") != "lesson_G4_A2_L003":
            fail(f"{scenario_id} current work object mismatch")

    if scenario_map["open_workbench"]["intent_result"].get("intent") != "view_today":
        fail("open_workbench intent mismatch")
    if scenario_map["confirm_draft"]["state_delta"].get("work_objects.lesson_G4_A2_L003.draft_status") != "confirmed":
        fail("confirm_draft does not confirm draft")
    if scenario_map["ask_today_work"]["intent_result"].get("intent") != "view_today":
        fail("ask_today_work intent mismatch")

    pending_notes = scenario_map["pending_draft_suggestion"]["composer_output"].get("agent_notes", [])
    if not pending_notes:
        fail("pending draft scenario has no agent notes")
    if pending_notes[0].get("source") != "structured_suggestion":
        fail("pending draft note is not structured suggestion")
    if pending_notes[0].get("attach_to") != "lesson_G4_A2_L003":
        fail("pending draft suggestion attach target mismatch")

    for rule in fixture.get("rules", []):
        validate_zero_cost(rule, rule.get("id", "rule"))

    forbidden_terms = contract.get("teacher_facing_forbidden_terms", [])
    visible_text = json.dumps(
        [scenario.get("composer_output", {}).get("visible_labels", []) for scenario in scenario_map.values()],
        ensure_ascii=False,
    )
    for term in forbidden_terms:
        if term in visible_text:
            fail(f"forbidden teacher-facing term appears: {term}")

    combined = contract_text + "\n" + report_text + "\n" + json.dumps(contract, ensure_ascii=False)
    required_terms = [
        "open workbench -> 0 token -> today work appears",
        "confirm draft -> 0 token -> work object state becomes confirmed",
        "structured suggestion attaches to the work object",
        "not a real Work State Manager implementation",
        "provider/model call",
    ]
    for term in required_terms:
        if term not in combined:
            fail(f"missing required term: {term}")

    zip_path = root / f"docs/audit_packages/{SLUG}.zip"
    if not zip_path.exists():
        fail(f"missing ZIP: {zip_path}")
    with zipfile.ZipFile(zip_path, "r") as zf:
        zip_entries = zf.namelist()

    for entry in zip_entries:
        normalized = entry.replace("\\", "/")
        if normalized.startswith("/") or ":" in normalized:
            fail(f"absolute or unsafe ZIP path: {entry}")
        lowered = normalized.lower()
        if any(part in lowered for part in FORBIDDEN_ZIP_PARTS):
            fail(f"forbidden ZIP entry: {entry}")

    manifest_entries = manifest.get("zip_entries", [])
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        fail("manifest alignment fields are not empty")
    if sorted(manifest_entries) != sorted(zip_entries):
        fail("manifest entries do not match ZIP")
    if manifest.get("zip_entry_count") != len(zip_entries):
        fail("zip_entry_count mismatch")

    print(MARKER)
    return 0


if __name__ == "__main__":
    sys.exit(main())
