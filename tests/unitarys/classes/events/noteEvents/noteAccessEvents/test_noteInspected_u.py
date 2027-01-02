"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteInspected
    target = NoteTarget()
    mothers = (NoteAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "noteAccessEvent",
        "event": "note inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note inspected event",
        "classDescription": "class contained all basic information/functinality of a note inspected event"
    }
