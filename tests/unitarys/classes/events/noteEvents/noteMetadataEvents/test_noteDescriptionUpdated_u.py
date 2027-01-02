"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteDescriptionUpdated
    target = NoteTarget()
    mothers = (NoteMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "noteMetadataEvent",
        "event": "note description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note description updated event",
        "classDescription": "class contained all basic information/functinality of a note description updated event"
    }
