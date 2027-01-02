"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteExpired
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "eventType": "noteLifeCycleEvent",
        "event": "note expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note expired event",
        "classDescription": "class contained all basic information/functinality of a note expired event"
    }
