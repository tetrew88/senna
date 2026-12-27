"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesFilePriority
    target = BytesFileTarget()
    mothers = (FailedChangeFilePriority, BytesFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesFileStateError",
        "event": "failed change bytes file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes file priority error"
    }
