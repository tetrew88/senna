"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCloneNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneNote
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed clone note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone note error",
        "classDescription": "class contained all basic information/functinality of a failed clone note error"
    }
