"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAttributeNotConform
    target = LogFileTarget()
    mothers = (FileAttributeNotConform, LogFileError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "logFileError",
        "event": "log file attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of log file attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a log file attribute not conform error"
    }
