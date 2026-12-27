"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileMetadataErrors.failedUpdateBytesConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFilePath
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFilePath, FailedUpdateConfigFilePath, BytesConfigFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "bytesConfigFileMetadataError",
        "event": "failed update bytes config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file path error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file path error"
    }
