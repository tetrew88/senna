"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.noteTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteTagsError
    target = NoteTarget()
    mothers = (ClassTagsError, NoteError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "noteTagsError",
        "event": "note tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note tags error",
        "classDescription": "class contained all basic information/functinality of all note tags error of the core"
    }
