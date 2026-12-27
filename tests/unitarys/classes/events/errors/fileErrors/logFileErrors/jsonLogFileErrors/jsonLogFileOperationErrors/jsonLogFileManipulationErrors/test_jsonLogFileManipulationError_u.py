"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileManipulationErrors.jsonLogFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileManipulationError
    target = JsonLogFileTarget()
    mothers = (JsonFileManipulationError, LogFileManipulationError, JsonLogFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "jsonLogFileManipulationError",
        "event": "json log file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file manipulation error",
        "classDescription": "class contained all basic information/functinality of all json log file manipulation error of the core"
    }
