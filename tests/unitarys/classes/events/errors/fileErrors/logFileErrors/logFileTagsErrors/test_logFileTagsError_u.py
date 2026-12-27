"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileTagsErrors.logFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileTagsError
    target = LogFileTarget()
    mothers = (FileTagsError, LogFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "logFileTagsError",
        "event": "log file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file tags error",
        "classDescription": "class contained all basic information/functinality of all log file tags error of the core"
    }
