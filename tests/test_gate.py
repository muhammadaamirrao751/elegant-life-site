"""The timer offers many slots; the robot must do real work only when it is due."""
import datetime as dt, os, sys, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import gate

NOW = dt.datetime(2026, 12, 12, 12, 0, tzinfo=dt.timezone.utc)


def ago(**kw):
    return NOW - dt.timedelta(**kw)


def job(conclusion, at, status="completed", name="update"):
    return {"name": name, "status": status, "conclusion": conclusion,
            "completed_at": at and at.strftime("%Y-%m-%dT%H:%M:%SZ")}


class Gate(unittest.TestCase):
    def test_timer_waits_after_a_recent_run(self):
        self.assertFalse(gate.due("schedule", NOW, ago(hours=1)))

    def test_timer_runs_when_the_last_run_is_old(self):
        self.assertTrue(gate.due("schedule", NOW, ago(hours=5, minutes=40)))

    def test_timer_runs_when_there_is_no_earlier_run(self):
        self.assertTrue(gate.due("schedule", NOW, None))

    def test_button_and_pushes_always_run(self):
        for event in ("push", "workflow_dispatch"):
            self.assertTrue(gate.due(event, NOW, ago(minutes=1)))

    def test_skipped_timer_slots_do_not_count_as_runs(self):
        jobs = [job("success", ago(minutes=5), name="gate"), job("skipped", ago(minutes=5)), job("success", ago(hours=7))]
        self.assertEqual(gate.last_work(jobs, NOW), ago(hours=7))

    def test_a_failed_run_counts_so_it_is_not_retried_every_half_hour(self):
        self.assertEqual(gate.last_work([job("failure", ago(hours=2))], NOW), ago(hours=2))

    def test_a_run_still_going_counts_as_now(self):
        self.assertEqual(gate.last_work([job(None, None, status="in_progress")], NOW), NOW)

    def test_a_cancelled_run_does_not_count(self):
        self.assertIsNone(gate.last_work([job("cancelled", ago(hours=1))], NOW))



class Triggers(unittest.TestCase):
    def test_a_push_from_the_daily_helper_starts_the_robot(self):
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".github", "workflows", "update.yml")
        with open(path, encoding="utf-8") as f:
            self.assertIn('"muse/**"', f.read())


if __name__ == "__main__":
    unittest.main()
