"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.noteSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_noteSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NoteSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NoteSerializationError
    target = NoteTarget()
    mothers = (ClassSerializationError, NoteError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationError",
        "event": "note serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of note serialization error",
        "classDescription": "class contained all basic information/functinality of all note serialization error of the core"
    }
