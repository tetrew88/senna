"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedChangeFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeFileState
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "fileStateError",
        "event": "failed change file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change file state error",
        "classDescription": "class contained all basic information/functinality of a failed change file state error"
    }
