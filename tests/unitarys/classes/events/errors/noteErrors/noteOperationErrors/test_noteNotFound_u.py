"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteNotFound
    target = NoteTarget()
    mothers = (NoteOperationError,)
    defaultValues = {
        "noteAction": "search",
        "eventType": "noteOperationError",
        "event": "note not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of note not found error",
        "classDescription": "class contained all basic information/functinality of a note not found error"
    }
