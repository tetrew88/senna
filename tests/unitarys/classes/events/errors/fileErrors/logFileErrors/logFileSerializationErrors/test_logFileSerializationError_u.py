"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.logFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileSerializationError
    target = LogFileTarget()
    mothers = (FileSerializationError, LogFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "logFileSerializationError",
        "event": "log file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file serialization error",
        "classDescription": "class contained all basic information/functinality of all log file serialization error of the core"
    }
