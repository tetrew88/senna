"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedInspectNote import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectNote_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectNote

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectNote
    target = NoteTarget()
    mothers = (NoteAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "noteAccessError",
        "event": "failed inspect note",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect note error",
        "classDescription": "class contained all basic information/functinality of a failed inspect note error"
    }
