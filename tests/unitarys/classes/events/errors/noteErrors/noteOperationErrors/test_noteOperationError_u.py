"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteOperationError
    target = NoteTarget()
    mothers = (NoteOperationEvent, NoteError)
    defaultValues = {
        "noteAction": "",
        "eventType": "noteOperationError",
        "event": "note operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note operation error",
        "classDescription": "class contained all basic information/functinality of all note operation error of the core"
    }
