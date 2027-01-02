"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedUpdateNoteTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteTags
    target = NoteTarget()
    mothers = (NoteTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "noteTagsError",
        "event": "failed update note tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note tags error",
        "classDescription": "class contained all basic information/functinality of a failed update note tags error"
    }
