"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.bytesLogFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileTagsError
    target = BytesLogFileTarget()
    mothers = (BytesFileTagsError, LogFileTagsError, BytesLogFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesLogFileTagsError",
        "event": "bytes log file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file tags error",
        "classDescription": "class contained all basic information/functinality of all bytes log file tags error of the core"
    }
