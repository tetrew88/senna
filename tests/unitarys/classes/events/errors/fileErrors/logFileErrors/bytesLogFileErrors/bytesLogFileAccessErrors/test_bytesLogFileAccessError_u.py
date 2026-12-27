"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAccessError
    target = BytesLogFileTarget()
    mothers = (BytesFileAccessError, LogFileAccessError, BytesLogFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesLogFileAccessError",
        "event": "bytes log file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes log file access error",
        "classDescription": "class contained all basic information/functinality of all bytes log file access error of the core"
    }
