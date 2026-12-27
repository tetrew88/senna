"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.logFileInformationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileInformationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileInformationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileInformationError
    target = LogFileTarget()
    mothers = (FileInformationError, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "get",
        "eventType": "logFileInformationError",
        "event": "log file information",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file information error",
        "classDescription": "class contained all basic information/functinality of a log file information error"
    }
