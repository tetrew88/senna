"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedDeserializeNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeNote
    target = NoteTarget()
    mothers = (NoteSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationError",
        "event": "failed deserialize note",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize note error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize note error"
    }
