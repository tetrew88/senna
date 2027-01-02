"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteLifeCycleError
    target = NoteTarget()
    mothers = (ClassLifeCycleError, NoteError)
    defaultValues = {
        "eventType": "noteLifeCycleError",
        "event": "note life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note life cycle error",
        "classDescription": "class contained all basic information/functinality of all note life cycle error of the core"
    }
