"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteExpiredError
    target = NoteTarget()
    mothers = (NoteLifeCycleError,)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "note expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of note expired error",
        "classDescription": "class contained all basic information/functinality of a note expired error"
    }
