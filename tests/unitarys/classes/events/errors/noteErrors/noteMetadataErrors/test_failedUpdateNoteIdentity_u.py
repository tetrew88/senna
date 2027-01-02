"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteIdentity
    target = NoteTarget()
    mothers = (NoteMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "noteMetadataError",
        "event": "failed update note identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note identity error",
        "classDescription": "class contained all basic information/functinality of a failed update note identity error"
    }
