"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteAccessEvent
    target = NoteTarget()
    mothers = (ClassAccessEvent, NoteEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "noteAccessEvent",
        "event": "note access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note access event",
        "classDescription": "class contained all basic information/functinality of a note access event"
    }
