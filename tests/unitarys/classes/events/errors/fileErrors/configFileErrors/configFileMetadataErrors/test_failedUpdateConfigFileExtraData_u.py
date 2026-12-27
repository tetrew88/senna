"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileExtraData
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileExtraData, ConfigFileMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "configFileMetadataError",
        "event": "failed update config file extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update config file extra data error"
    }
