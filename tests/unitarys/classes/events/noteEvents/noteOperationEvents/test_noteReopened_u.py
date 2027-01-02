"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteReopened import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteReopened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteReopened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteReopened
    target = NoteTarget()
    mothers = (NoteOperationEvent,)
    defaultValues = {
        "noteAction": "reopen",
        "eventType": "noteOperationEvent",
        "event": "note reopened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note reopened event",
        "classDescription": "class contained all basic information/functinality of a note reopened event"
    }
