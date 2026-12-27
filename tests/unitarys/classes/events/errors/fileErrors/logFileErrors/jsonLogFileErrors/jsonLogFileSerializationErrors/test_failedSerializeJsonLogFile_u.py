"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedSerializeJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedSerializeJsonFile, FailedSerializeLogFile, JsonLogFileSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationError",
        "event": "failed serialize json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize json log file error",
        "classDescription": "class contained all basic information/functinality of a failed serialize json log file error"
    }
