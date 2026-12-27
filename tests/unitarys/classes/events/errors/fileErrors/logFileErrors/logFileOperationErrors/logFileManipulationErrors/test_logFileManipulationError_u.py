"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileManipulationErrors.logFileManipulationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileManipulationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileManipulationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileManipulationError
    target = LogFileTarget()
    mothers = (FileManipulationError, LogFileOperationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "",
        "eventType": "logFileManipulationError",
        "event": "log file manipulation error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file manipulation error",
        "classDescription": "class contained all basic information/functinality of all log file manipulation error of the core"
    }
