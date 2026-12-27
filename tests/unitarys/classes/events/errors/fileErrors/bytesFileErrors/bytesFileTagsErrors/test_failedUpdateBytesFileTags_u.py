"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedUpdateBytesFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesFileTags
    target = BytesFileTarget()
    mothers = (FailedUpdateFileTags, BytesFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "bytesFileTagsError",
        "event": "failed update bytes file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes file tags error"
    }
