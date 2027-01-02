"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteAttributeNotConform
    target = NoteTarget()
    mothers = (ClassAttributeNotConform, NoteError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "noteError",
        "event": "note attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of note attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a note attribute not conform error"
    }
