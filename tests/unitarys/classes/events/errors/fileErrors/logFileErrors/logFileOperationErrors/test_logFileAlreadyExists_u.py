"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAlreadyExists
    target = LogFileTarget()
    mothers = (FileAlreadyExists, LogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileOperationError",
        "event": "log file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of log file already exists error",
        "classDescription": "class contained all basic information/functinality of a log file already exists error"
    }
