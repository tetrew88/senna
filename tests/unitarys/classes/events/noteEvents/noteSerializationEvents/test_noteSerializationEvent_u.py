"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteSerializationEvent
    target = NoteTarget()
    mothers = (ClassSerializationEvent, NoteEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationEvent",
        "event": "note serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note serialization event",
        "classDescription": "class contained all basic information/functinality of a note serialization event"
    }
