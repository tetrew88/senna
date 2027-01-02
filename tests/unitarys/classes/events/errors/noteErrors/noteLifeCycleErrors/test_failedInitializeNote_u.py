"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedInitializeNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeNote
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed initialize note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize note error",
        "classDescription": "class contained all basic information/functinality of a failed initialize note error"
    }
