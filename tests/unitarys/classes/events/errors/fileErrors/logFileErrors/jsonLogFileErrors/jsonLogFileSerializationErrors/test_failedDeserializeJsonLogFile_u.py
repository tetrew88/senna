"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedDeserializeJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedDeserializeJsonFile, FailedDeserializeLogFile, JsonLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationError",
        "event": "failed deserialize json log file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize json log file error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize json log file error"
    }
