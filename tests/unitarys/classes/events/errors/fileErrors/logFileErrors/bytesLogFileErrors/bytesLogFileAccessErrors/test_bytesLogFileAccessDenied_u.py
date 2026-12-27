"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAccessDenied
    target = BytesLogFileTarget()
    mothers = (BytesFileAccessDenied, LogFileAccessDenied, BytesLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesLogFileAccessError",
        "event": "bytes log file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of bytes log file access denied error",
        "classDescription": "class contained all basic information/functinality of a bytes log file access denied error"
    }
