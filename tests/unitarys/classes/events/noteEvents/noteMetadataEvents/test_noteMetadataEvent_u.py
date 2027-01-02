"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteMetadataEvent
    target = NoteTarget()
    mothers = (ClassMetadataEvent, NoteEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "noteMetadataEvent",
        "event": "note metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note metadata event",
        "classDescription": "class contained all basic information/functinality of a note metadata event"
    }
