"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileTagsErrors.failedAddBytesFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBytesFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBytesFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBytesFileTag
    target = BytesFileTarget()
    mothers = (FailedAddFileTag, BytesFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "bytesFileTagsError",
        "event": "failed add bytes file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add bytes file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add bytes file tag error"
    }
