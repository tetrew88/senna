"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileRequiredKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileRequiredKeys
    target = ConfigFileTarget()
    mothers = (ConfigFileMetadataError,)
    defaultValues = {
        "metadataField": "configRequiredKeys",
        "modifiedKeys": ['configRequiredKeys'],
        "eventType": "configFileMetadataError",
        "event": "failed update config file required keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file required keys error",
        "classDescription": "class contained all basic information/functinality of a failed update config file required keys error"
    }
