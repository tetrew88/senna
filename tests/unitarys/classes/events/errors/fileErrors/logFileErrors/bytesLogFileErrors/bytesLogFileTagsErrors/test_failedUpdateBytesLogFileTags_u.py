"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedUpdateBytesLogFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesLogFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesLogFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesLogFileTags
    target = BytesLogFileTarget()
    mothers = (FailedUpdateBytesFileTags, FailedUpdateLogFileTags, BytesLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "bytesLogFileTagsError",
        "event": "failed update bytes log file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes log file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes log file tags error"
    }
