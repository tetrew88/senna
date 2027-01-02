"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteDeserialized
    target = NoteTarget()
    mothers = (NoteSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationEvent",
        "event": "note deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note deserialized event",
        "classDescription": "class contained all basic information/functinality of a note deserialized event"
    }
