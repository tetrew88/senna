"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedAddNoteTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddNoteTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddNoteTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddNoteTag
    target = NoteTarget()
    mothers = (NoteTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "noteTagsError",
        "event": "failed add note tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add note tag error",
        "classDescription": "class contained all basic information/functinality of a failed add note tag error"
    }
