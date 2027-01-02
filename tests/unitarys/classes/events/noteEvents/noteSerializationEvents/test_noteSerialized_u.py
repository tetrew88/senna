"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteSerialized
    target = NoteTarget()
    mothers = (NoteSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationEvent",
        "event": "note serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note serialized event",
        "classDescription": "class contained all basic information/functinality of a note serialized event"
    }
