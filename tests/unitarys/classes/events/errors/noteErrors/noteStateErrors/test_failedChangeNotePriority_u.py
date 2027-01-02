"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNotePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeNotePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeNotePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeNotePriority
    target = NoteTarget()
    mothers = (NoteStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "noteStateError",
        "event": "failed change note priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change note priority error",
        "classDescription": "class contained all basic information/functinality of a failed change note priority error"
    }
