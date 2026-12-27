"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileError
    target = BytesLogFileTarget()
    mothers = (BytesLogFileEvent, BytesFileError, LogFileError)
    defaultValues = {
        "eventType": "bytesLogFileError",
        "event": "bytes log file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file error",
        "classDescription": "class contained all basic information/functinality of all bytes log file error of the core"
    }
