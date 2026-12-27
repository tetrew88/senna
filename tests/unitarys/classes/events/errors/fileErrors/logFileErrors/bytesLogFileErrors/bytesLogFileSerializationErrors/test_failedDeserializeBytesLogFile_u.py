"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileSerializationErrors.failedDeserializeBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedDeserializeBytesFile, FailedDeserializeLogFile, BytesLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "bytesLogFileSerializationError",
        "event": "failed deserialize bytes log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize bytes log file error"
    }
