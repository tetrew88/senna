"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFilePath
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFilePath, FailedUpdateConfigFilePath, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file path error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file path error"
    }
