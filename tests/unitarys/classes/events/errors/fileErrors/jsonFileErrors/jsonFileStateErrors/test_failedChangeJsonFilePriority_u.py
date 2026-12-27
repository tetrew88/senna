"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedChangeJsonFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeJsonFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeJsonFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeJsonFilePriority
    target = JsonFileTarget()
    mothers = (FailedChangeFilePriority, JsonFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "jsonFileStateError",
        "event": "failed change json file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change json file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change json file priority error"
    }
