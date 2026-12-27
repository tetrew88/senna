"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedUpdateBytesConfigFileTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileTags
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileTags, FailedUpdateConfigFileTags, BytesConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "bytesConfigFileTagsError",
        "event": "failed update bytes config file tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file tags error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file tags error"
    }
