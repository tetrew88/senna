"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedRemoveBytesFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBytesFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBytesFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBytesFileTag
    target = BytesFileTarget()
    mothers = (FailedRemoveFileTag, BytesFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "bytesFileTagsError",
        "event": "failed remove bytes file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove bytes file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove bytes file tag error"
    }
