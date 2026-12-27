"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedAddBytesLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBytesLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBytesLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBytesLogFileTag
    target = BytesLogFileTarget()
    mothers = (FailedAddBytesFileTag, FailedAddLogFileTag, BytesLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "bytesLogFileTagsError",
        "event": "failed add bytes log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add bytes log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add bytes log file tag error"
    }
