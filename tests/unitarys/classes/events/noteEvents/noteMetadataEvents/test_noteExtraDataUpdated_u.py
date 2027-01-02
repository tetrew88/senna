"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteExtraDataUpdated
    target = NoteTarget()
    mothers = (NoteMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "noteMetadataEvent",
        "event": "note extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note extra data updated event",
        "classDescription": "class contained all basic information/functinality of a note extra data updated event"
    }
