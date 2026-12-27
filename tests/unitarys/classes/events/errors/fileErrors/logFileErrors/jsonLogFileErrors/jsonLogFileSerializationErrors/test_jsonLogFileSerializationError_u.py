"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.jsonLogFileSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileSerializationError
    target = JsonLogFileTarget()
    mothers = (JsonFileSerializationError, LogFileSerializationError, JsonLogFileError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationError",
        "event": "json log file serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file serialization error",
        "classDescription": "class contained all basic information/functinality of all json log file serialization error of the core"
    }
