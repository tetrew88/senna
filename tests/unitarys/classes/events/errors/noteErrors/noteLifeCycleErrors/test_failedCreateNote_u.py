"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedCreateNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateNote
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed create note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create note error",
        "classDescription": "class contained all basic information/functinality of a failed create note error"
    }
