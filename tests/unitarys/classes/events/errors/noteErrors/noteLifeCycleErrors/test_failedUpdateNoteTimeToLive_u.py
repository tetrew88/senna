"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNoteTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNoteTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNoteTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNoteTimeToLive
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "failed update note time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update note time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update note time to live error"
    }
