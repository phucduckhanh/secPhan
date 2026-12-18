# © 2026 @phucduckhanh · Bảo lưu mọi quyền.
"""Reference event/state engine for forPhan.

This module is deliberately independent from Pine.  It defines the event
contract that the Pine indicator and future Strategy implementation must
match, so changes can be tested without changing secPhan's baseline.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Optional


class EventType(str, Enum):
    EARLY_ENTRY = "EARLY_ENTRY"
    BREAKOUT_ENTRY = "BREAKOUT_ENTRY"
    CONTINUATION = "CONTINUATION"
    RE_ENTRY = "RE_ENTRY"
    CONFIRMED_ENTRY = "CONFIRMED_ENTRY"
    TP1_TOUCH = "TP1_TOUCH"
    TP2_TOUCH = "TP2_TOUCH"
    TP3_TOUCH = "TP3_TOUCH"
    TRAIL_UPDATE = "TRAIL_UPDATE"
    EARLY_EXIT = "EARLY_EXIT"
    CONFIRMED_EXIT = "CONFIRMED_EXIT"
    DATA_WARNING = "DATA_WARNING"


EVENT_TYPES = frozenset(item.value for item in EventType)


class Position(str, Enum):
    FLAT = "FLAT"
    LONG = "LONG"
    SHORT = "SHORT"


@dataclass(frozen=True)
class Event:
    event_id: str
    event_type: EventType
    direction: int
    signal_time: int
    price: float
    mode: str = "BALANCED"
    reason: str = ""
    confirmed: bool = False


@dataclass
class Engine:
    """Small deterministic state machine used as the event contract."""

    position: Position = Position.FLAT
    entry_event_id: Optional[str] = None
    emitted: set[str] = None

    def __post_init__(self) -> None:
        if self.emitted is None:
            self.emitted = set()

    def emit(self, event: Event) -> Optional[Event]:
        """Emit each event id once and apply only valid position transitions."""
        if event.event_id in self.emitted:
            return None

        # Pine advisory events never open a position. Early and re-entry
        # alerts require a flat engine, while continuation requires a position.
        if event.event_type is EventType.CONFIRMED_ENTRY:
            if self.position is not Position.FLAT or event.direction not in (-1, 1):
                return None
            self.position = Position.LONG if event.direction == 1 else Position.SHORT
            self.entry_event_id = event.event_id
        elif event.event_type in {EventType.EARLY_ENTRY, EventType.BREAKOUT_ENTRY,
                                  EventType.RE_ENTRY}:
            if self.position is not Position.FLAT or event.direction not in (-1, 1):
                return None
        elif event.event_type in {EventType.EARLY_EXIT, EventType.CONFIRMED_EXIT}:
            if self.position is Position.FLAT:
                return None
            self.position = Position.FLAT
            self.entry_event_id = None
        elif event.event_type in {EventType.CONTINUATION, EventType.TP1_TOUCH,
                                  EventType.TP2_TOUCH, EventType.TP3_TOUCH,
                                  EventType.TRAIL_UPDATE}:
            if self.position is Position.FLAT:
                return None
            side = 1 if self.position is Position.LONG else -1
            if event.direction != side:
                return None

        self.emitted.add(event.event_id)
        return event
