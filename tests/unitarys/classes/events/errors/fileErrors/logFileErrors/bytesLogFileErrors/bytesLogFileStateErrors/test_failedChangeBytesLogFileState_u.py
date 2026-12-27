"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFileState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesLogFileState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesLogFileState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesLogFileState
    target = BytesLogFileTarget()
    mothers = (FailedChangeBytesFileState, FailedChangeLogFileState, BytesLogFileStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesLogFileStateError",
        "event": "failed change bytes log file state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes log file state error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes log file state error"
    }
