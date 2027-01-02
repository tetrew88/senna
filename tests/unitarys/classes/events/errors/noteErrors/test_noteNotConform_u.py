"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteNotConform
    target = NoteTarget()
    mothers = (ClassNotConform, NoteError)
    defaultValues = {
        "eventType": "noteError",
        "event": "note not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of note not conform error",
        "classDescription": "class contained all basic information/functinality of a note not conform error"
    }
