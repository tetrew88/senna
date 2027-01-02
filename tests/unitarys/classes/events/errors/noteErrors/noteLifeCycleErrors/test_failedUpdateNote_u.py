"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNote
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed update note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note error",
        "classDescription": "class contained all basic information/functinality of a failed update note error"
    }
