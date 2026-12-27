"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileRequiredKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileRequiredKeys
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateConfigFileRequiredKeys, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "configRequiredKeys",
        "modifiedKeys": ['configRequiredKeys'],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file required keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file required keys error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file required keys error"
    }
