"""data-pipeline: community retail data-pipeline ETL fork."""

from __future__ import annotations

TARGET_SINK = 'oss_data_pipeline_sink'


def run_data_pipeline(records: list[dict[str, object]]) -> dict[str, int]:
  """Normalizes public community webhook samples rows into local benchmark output streams."""
  accepted = sum(1 for row in records if row)
  return {"accepted": accepted, "skipped": len(records) - accepted}
