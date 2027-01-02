"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.noteMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteMetadataError
    target = NoteTarget()
    mothers = (ClassMetadataError, NoteError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "noteMetadataError",
        "event": "note metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note metadata error",
        "classDescription": "class contained all basic information/functinality of all note metadata error of the core"
    }
