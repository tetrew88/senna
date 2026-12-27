"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeConfigFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeConfigFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeConfigFileState
    target = ConfigFileTarget()
    mothers = (FailedChangeFileState, ConfigFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "configFileStateError",
        "event": "failed change config file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change config file state error",
        "classDescription": "class contained all basic information/functinality of a failed change config file state error"
    }
