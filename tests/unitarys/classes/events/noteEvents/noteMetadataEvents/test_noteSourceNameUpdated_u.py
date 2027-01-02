"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteSourceNameUpdated
    target = NoteTarget()
    mothers = (NoteMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "noteMetadataEvent",
        "event": "note source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note source name updated event",
        "classDescription": "class contained all basic information/functinality of a note source name updated event"
    }
