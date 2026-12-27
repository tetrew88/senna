"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesConfigFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesConfigFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesConfigFileState
    target = BytesConfigFileTarget()
    mothers = (FailedChangeBytesFileState, FailedChangeConfigFileState, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesConfigFileStateError",
        "event": "failed change bytes config file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes config file state error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes config file state error"
    }
