"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFilePath import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFilePath_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFilePath

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFilePath
    target = ConfigFileTarget()
    mothers = (FailedUpdateFilePath, ConfigFileMetadataError)
    defaultValues = {
        "metadataField": "filePath",
        "modifiedKeys": ['filePath'],
        "eventType": "configFileMetadataError",
        "event": "failed update config file path",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file path error",
        "classDescription": "class contained all basic information/functinality of a failed update config file path error"
    }
