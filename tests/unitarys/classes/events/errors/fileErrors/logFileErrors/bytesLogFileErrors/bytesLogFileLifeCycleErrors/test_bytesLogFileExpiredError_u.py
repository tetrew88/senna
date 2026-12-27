"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileExpiredError
    target = BytesLogFileTarget()
    mothers = (BytesFileExpiredError, LogFileExpiredError, BytesLogFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "bytes log file expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of bytes log file expired error",
        "classDescription": "class contained all basic information/functinality of a bytes log file expired error"
    }
