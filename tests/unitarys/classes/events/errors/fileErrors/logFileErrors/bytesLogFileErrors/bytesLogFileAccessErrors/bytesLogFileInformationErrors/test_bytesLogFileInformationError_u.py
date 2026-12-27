"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.bytesLogFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileInformationError
    target = BytesLogFileTarget()
    mothers = (BytesFileInformationError, LogFileInformationError, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "bytesLogFileInformationError",
        "event": "bytes log file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file information error",
        "classDescription": "class contained all basic information/functinality of a bytes log file information error"
    }
