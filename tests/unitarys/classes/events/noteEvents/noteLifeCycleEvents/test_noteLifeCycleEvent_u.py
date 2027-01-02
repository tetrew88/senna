"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteLifeCycleEvent
    target = NoteTarget()
    mothers = (ClassLifeCycleEvent, NoteEvent)
    defaultValues = {
        "eventType": "noteLifeCycleEvent",
        "event": "note life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note life cycle event",
        "classDescription": "class contained all basic information/functinality of a note life cycle event"
    }
