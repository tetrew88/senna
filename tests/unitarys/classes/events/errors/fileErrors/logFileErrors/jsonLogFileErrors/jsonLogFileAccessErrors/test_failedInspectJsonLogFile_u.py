"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedInspectJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedInspectJsonFile, FailedInspectLogFile, JsonLogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "jsonLogFileAccessError",
        "event": "failed inspect json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect json log file error",
        "classDescription": "class contained all basic information/functinality of a failed inspect json log file error"
    }
