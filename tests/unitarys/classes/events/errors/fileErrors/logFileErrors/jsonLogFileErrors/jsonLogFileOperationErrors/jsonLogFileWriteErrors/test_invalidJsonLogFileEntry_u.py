"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.invalidJsonLogFileEntry import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonLogFileEntry_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonLogFileEntry

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonLogFileEntry
    target = JsonLogFileTarget()
    mothers = (InvalidJsonFileData, InvalidLogFileEntry, JsonLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonLogFileWriteError",
        "event": "invalid json log file entry",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json log file entry error",
        "classDescription": "class contained all basic information/functinality of a invalid json log file entry error"
    }
