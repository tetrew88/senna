"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonFileState
    target = JsonFileTarget()
    mothers = (FailedChangeFileState, JsonFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonFileStateError",
        "event": "failed change json file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json file state error",
        "classDescription": "class contained all basic information/functinality of a failed change json file state error"
    }
