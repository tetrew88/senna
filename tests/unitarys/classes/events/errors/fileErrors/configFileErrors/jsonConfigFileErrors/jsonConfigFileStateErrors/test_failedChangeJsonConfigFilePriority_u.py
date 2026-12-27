"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonConfigFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonConfigFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonConfigFilePriority
    target = JsonConfigFileTarget()
    mothers = (FailedChangeJsonFilePriority, FailedChangeConfigFilePriority, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonConfigFileStateError",
        "event": "failed change json config file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json config file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change json config file priority error"
    }
