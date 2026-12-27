"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedAddBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddBytesConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddBytesConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddBytesConfigFileTag
    target = BytesConfigFileTarget()
    mothers = (FailedAddBytesFileTag, FailedAddConfigFileTag, BytesConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "bytesConfigFileTagsError",
        "event": "failed add bytes config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add bytes config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add bytes config file tag error"
    }
