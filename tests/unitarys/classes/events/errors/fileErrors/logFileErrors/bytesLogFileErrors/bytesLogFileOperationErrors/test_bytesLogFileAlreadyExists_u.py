"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileAlreadyExists
    target = BytesLogFileTarget()
    mothers = (BytesFileAlreadyExists, LogFileAlreadyExists, BytesLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileOperationError",
        "event": "bytes log file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes log file already exists error",
        "classDescription": "class contained all basic information/functinality of a bytes log file already exists error"
    }
