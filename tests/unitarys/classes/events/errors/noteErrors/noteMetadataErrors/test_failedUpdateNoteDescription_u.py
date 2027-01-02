"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteDescription
    target = NoteTarget()
    mothers = (NoteMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "noteMetadataError",
        "event": "failed update note description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note description error",
        "classDescription": "class contained all basic information/functinality of a failed update note description error"
    }
