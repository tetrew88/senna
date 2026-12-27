"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedChangeBytesLogFilePriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeBytesLogFilePriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeBytesLogFilePriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeBytesLogFilePriority
    target = BytesLogFileTarget()
    mothers = (FailedChangeBytesFilePriority, FailedChangeLogFilePriority, BytesLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "bytesLogFileStateError",
        "event": "failed change bytes log file priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change bytes log file priority error",
        "classDescription": "class contained all basic information/functinality of a failed change bytes log file priority error"
    }
