"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedSerializeNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeNote
    target = NoteTarget()
    mothers = (NoteSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "noteSerializationError",
        "event": "failed serialize note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize note error",
        "classDescription": "class contained all basic information/functinality of a failed serialize note error"
    }
