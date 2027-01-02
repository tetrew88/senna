"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedResetNoteTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetNoteTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetNoteTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetNoteTimeToLive
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed reset note time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset note time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset note time to live error"
    }
