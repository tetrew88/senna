"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileTagsErrors.bytesConfigFileTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileTagsError
    target = BytesConfigFileTarget()
    mothers = (BytesFileTagsError, ConfigFileTagsError, BytesConfigFileError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "bytesConfigFileTagsError",
        "event": "bytes config file tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes config file tags error",
        "classDescription": "class contained all basic information/functinality of all bytes config file tags error of the core"
    }
