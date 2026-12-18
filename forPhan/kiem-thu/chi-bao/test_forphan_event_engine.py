# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
import importlib.util
import pathlib
import unittest


MODULE = pathlib.Path(__file__).parents[2] / "nghien-cuu" / "forphan_event_engine.py"
SPEC = importlib.util.spec_from_file_location("forphan_event_engine", MODULE.resolve())
EVENT_ENGINE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(EVENT_ENGINE)
Engine = EVENT_ENGINE.Engine
Event = EVENT_ENGINE.Event
EventType = EVENT_ENGINE.EventType
Position = EVENT_ENGINE.Position


class ForPhanEventEngineTests(unittest.TestCase):
    def event(self, event_id, event_type, direction=1, confirmed=False):
        return Event(event_id, event_type, direction, 100, 100.0, confirmed=confirmed)

    def test_entry_is_emitted_once(self):
        engine = Engine()
        event = self.event("e1", EventType.CONFIRMED_ENTRY)
        self.assertIs(engine.emit(event), event)
        self.assertIsNone(engine.emit(event))
        self.assertEqual(engine.position, Position.LONG)

    def test_duplicate_entry_while_in_position_is_rejected(self):
        engine = Engine()
        engine.emit(self.event("e1", EventType.CONFIRMED_ENTRY))
        self.assertIsNone(engine.emit(self.event("e2", EventType.RE_ENTRY)))
        self.assertEqual(engine.position, Position.LONG)

    def test_exit_transitions_to_flat_once(self):
        engine = Engine()
        engine.emit(self.event("e1", EventType.CONFIRMED_ENTRY))
        exit_event = self.event("x1", EventType.CONFIRMED_EXIT, direction=-1, confirmed=True)
        self.assertIs(engine.emit(exit_event), exit_event)
        self.assertIsNone(engine.emit(exit_event))
        self.assertEqual(engine.position, Position.FLAT)

    def test_advisories_do_not_open_positions(self):
        engine = Engine()
        for kind in (EventType.EARLY_ENTRY, EventType.BREAKOUT_ENTRY, EventType.RE_ENTRY):
            event = self.event(kind.value, kind)
            self.assertIs(engine.emit(event), event)
            self.assertEqual(engine.position, Position.FLAT)
            self.assertIsNone(engine.entry_event_id)
            self.assertIsNone(engine.emit(event))
        confirmed = self.event("confirmed", EventType.CONFIRMED_ENTRY, confirmed=True)
        self.assertIs(engine.emit(confirmed), confirmed)
        self.assertEqual(engine.position, Position.LONG)

    def test_position_events_require_matching_open_position(self):
        engine = Engine()
        continuation = self.event("c", EventType.CONTINUATION)
        self.assertIsNone(engine.emit(continuation))
        engine.emit(self.event("entry", EventType.CONFIRMED_ENTRY))
        self.assertIsNone(engine.emit(self.event("wrong", EventType.CONTINUATION, -1)))
        self.assertIs(engine.emit(continuation), continuation)
        for kind in (EventType.TP1_TOUCH, EventType.TP2_TOUCH, EventType.TP3_TOUCH,
                     EventType.TRAIL_UPDATE):
            event = self.event(kind.value, kind)
            self.assertIs(engine.emit(event), event)
            self.assertEqual(engine.position, Position.LONG)
        engine.emit(self.event("exit", EventType.CONFIRMED_EXIT, -1))
        self.assertIsNone(engine.emit(self.event("late", EventType.TP1_TOUCH)))

    def test_invalid_entry_direction_is_rejected(self):
        engine = Engine()
        self.assertIsNone(engine.emit(self.event("bad", EventType.CONFIRMED_ENTRY, 0)))
        self.assertEqual(engine.position, Position.FLAT)

    def test_exit_when_flat_is_rejected(self):
        engine = Engine()
        self.assertIsNone(engine.emit(self.event("x1", EventType.EARLY_EXIT, direction=-1)))
        self.assertEqual(engine.position, Position.FLAT)


if __name__ == "__main__":
    unittest.main()
