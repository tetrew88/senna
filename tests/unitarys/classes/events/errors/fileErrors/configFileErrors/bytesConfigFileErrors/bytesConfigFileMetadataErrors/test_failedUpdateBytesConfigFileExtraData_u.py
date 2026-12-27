"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileExtraData
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFileExtraData, FailedUpdateConfigFileExtraData, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file extra data error"
    }
