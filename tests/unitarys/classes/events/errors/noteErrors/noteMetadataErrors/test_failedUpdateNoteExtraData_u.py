"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteExtraData
    target = NoteTarget()
    mothers = (NoteMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "noteMetadataError",
        "event": "failed update note extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update note extra data error"
    }
