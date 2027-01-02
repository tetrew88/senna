"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteInitialized
    target = NoteTarget()
    mothers = (NoteLifeCycleEvent,)
    defaultValues = {
        "eventType": "noteLifeCycleEvent",
        "event": "note initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note initialized event",
        "classDescription": "class contained all basic information/functinality of a note initialized event"
    }
