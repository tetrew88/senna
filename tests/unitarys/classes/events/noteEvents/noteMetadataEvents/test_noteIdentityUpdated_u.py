"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteIdentityUpdated
    target = NoteTarget()
    mothers = (NoteMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "noteMetadataEvent",
        "event": "note identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note identity updated event",
        "classDescription": "class contained all basic information/functinality of a note identity updated event"
    }
