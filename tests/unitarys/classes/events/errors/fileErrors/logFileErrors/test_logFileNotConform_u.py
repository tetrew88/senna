"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileNotConform
    target = LogFileTarget()
    mothers = (FileNotConform, LogFileError)
    defaultValues = {
        "eventType": "logFileError",
        "event": "log file not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of log file not conform error",
        "classDescription": "class contained all basic information/functinality of a log file not conform error"
    }
