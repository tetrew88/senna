"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.invalidBytesLogFileEntry import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidBytesLogFileEntry_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidBytesLogFileEntry

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidBytesLogFileEntry
    target = BytesLogFileTarget()
    mothers = (InvalidBytesFileData, InvalidLogFileEntry, BytesLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesLogFileWriteError",
        "event": "invalid bytes log file entry",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid bytes log file entry error",
        "classDescription": "class contained all basic information/functinality of a invalid bytes log file entry error"
    }
