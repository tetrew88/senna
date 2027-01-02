"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedRemoveNoteTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveNoteTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveNoteTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveNoteTag
    target = NoteTarget()
    mothers = (NoteTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "noteTagsError",
        "event": "failed remove note tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove note tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove note tag error"
    }
