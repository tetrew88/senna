"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedChangeBytesConfigFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesConfigFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesConfigFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesConfigFilePriority
    target = BytesConfigFileTarget()
    mothers = (FailedChangeBytesFilePriority, FailedChangeConfigFilePriority, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesConfigFileStateError",
        "event": "failed change bytes config file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes config file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes config file priority error"
    }
