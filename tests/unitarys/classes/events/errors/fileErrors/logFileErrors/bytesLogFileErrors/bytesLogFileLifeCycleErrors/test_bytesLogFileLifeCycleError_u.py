"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.bytesLogFileLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileLifeCycleError
    target = BytesLogFileTarget()
    mothers = (BytesFileLifeCycleError, LogFileLifeCycleError, BytesLogFileError)
    defaultValues = {
        "eventType": "bytesLogFileLifeCycleError",
        "event": "bytes log file life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file life cycle error",
        "classDescription": "class contained all basic information/functinality of all bytes log file life cycle error of the core"
    }
