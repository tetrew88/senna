"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteOperationEvent
    target = NoteTarget()
    mothers = (NoteEvent,)
    defaultValues = {
        "noteAction": "",
        "eventType": "noteOperationEvent",
        "event": "note operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note operation event",
        "classDescription": "class contained all basic information/functinality of all note operation event of the core"
    }
