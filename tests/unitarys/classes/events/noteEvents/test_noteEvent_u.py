"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteEvent
    target = NoteTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "noteEvent",
        "event": "note event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note event",
        "classDescription": "class contained all basic information/functinality of all note event of the core"
    }
