"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.invalidLogFileEntry import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidLogFileEntry_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidLogFileEntry

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidLogFileEntry
    target = LogFileTarget()
    mothers = (LogFileWriteError,)
    defaultValues = {
        "fileAction": "write",
        "eventType": "logFileWriteError",
        "event": "invalid log file entry",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid log file entry error",
        "classDescription": "class contained all basic information/functinality of a invalid log file entry error"
    }
