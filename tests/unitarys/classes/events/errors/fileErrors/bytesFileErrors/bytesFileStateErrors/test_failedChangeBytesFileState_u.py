"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedChangeBytesFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesFileState
    target = BytesFileTarget()
    mothers = (FailedChangeFileState, BytesFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesFileStateError",
        "event": "failed change bytes file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes file state error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes file state error"
    }
