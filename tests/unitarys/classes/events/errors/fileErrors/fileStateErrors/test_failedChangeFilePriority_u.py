"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedChangeFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeFilePriority
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "fileStateError",
        "event": "failed change file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change file priority error"
    }
