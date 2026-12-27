"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeConfigFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeConfigFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeConfigFilePriority
    target = ConfigFileTarget()
    mothers = (FailedChangeFilePriority, ConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "configFileStateError",
        "event": "failed change config file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change config file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change config file priority error"
    }
