"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteSourceName
    target = NoteTarget()
    mothers = (NoteMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "noteMetadataError",
        "event": "failed update note source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note source name error",
        "classDescription": "class contained all basic information/functinality of a failed update note source name error"
    }
