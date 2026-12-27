"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonConfigFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonConfigFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonConfigFileState
    target = JsonConfigFileTarget()
    mothers = (FailedChangeJsonFileState, FailedChangeConfigFileState, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonConfigFileStateError",
        "event": "failed change json config file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json config file state error",
        "classDescription": "class contained all basic information/functinality of a failed change json config file state error"
    }
