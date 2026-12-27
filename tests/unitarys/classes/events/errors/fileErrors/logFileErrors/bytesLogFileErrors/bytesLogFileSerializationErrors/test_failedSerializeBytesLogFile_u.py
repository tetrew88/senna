"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.failedSerializeBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedSerializeBytesFile, FailedSerializeLogFile, BytesLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationError",
        "event": "failed serialize bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize bytes log file error"
    }
