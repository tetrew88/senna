"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedInspectLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectLogFile
    target = LogFileTarget()
    mothers = (FailedInspectFile, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "logFileAccessError",
        "event": "failed inspect log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect log file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect log file error"
    }
