"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteError
    target = NoteTarget()
    mothers = (NoteEvent, ClassError)
    defaultValues = {
        "eventType": "noteError",
        "event": "note error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of note error",
        "classDescription": "class contained all basic information/functinality of all note error of the core"
    }
