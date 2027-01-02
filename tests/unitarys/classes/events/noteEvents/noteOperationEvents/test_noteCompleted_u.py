"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteCompleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteCompleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteCompleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteCompleted
    target = NoteTarget()
    mothers = (NoteOperationEvent,)
    defaultValues = {
        "noteAction": "complete",
        "eventType": "noteOperationEvent",
        "event": "note completed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note completed event",
        "classDescription": "class contained all basic information/functinality of a note completed event"
    }
