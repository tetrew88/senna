"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileTagsErrors.failedRemoveBytesLogFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBytesLogFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBytesLogFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBytesLogFileTag
    target = BytesLogFileTarget()
    mothers = (FailedRemoveBytesFileTag, FailedRemoveLogFileTag, BytesLogFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "bytesLogFileTagsError",
        "event": "failed remove bytes log file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove bytes log file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove bytes log file tag error"
    }
