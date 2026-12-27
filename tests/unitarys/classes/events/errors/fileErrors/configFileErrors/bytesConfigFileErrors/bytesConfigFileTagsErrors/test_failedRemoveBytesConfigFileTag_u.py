"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.failedRemoveBytesConfigFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveBytesConfigFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveBytesConfigFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveBytesConfigFileTag
    target = BytesConfigFileTarget()
    mothers = (FailedRemoveBytesFileTag, FailedRemoveConfigFileTag, BytesConfigFileTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "bytesConfigFileTagsError",
        "event": "failed remove bytes config file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove bytes config file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove bytes config file tag error"
    }
