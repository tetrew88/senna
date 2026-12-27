"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileManipulationErrors.bytesLogFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileManipulationError
    target = BytesLogFileTarget()
    mothers = (BytesFileManipulationError, LogFileManipulationError, BytesLogFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "bytesLogFileManipulationError",
        "event": "bytes log file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file manipulation error",
        "classDescription": "class contained all basic information/functinality of all bytes log file manipulation error of the core"
    }
