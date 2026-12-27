"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.failedDeserializeLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeLogFile
    target = LogFileTarget()
    mothers = (FailedDeserializeFile, LogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "logFileSerializationError",
        "event": "failed deserialize log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize log file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize log file error"
    }
