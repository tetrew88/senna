"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileRequiredKeys import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileRequiredKeys_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileRequiredKeys

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileRequiredKeys
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateConfigFileRequiredKeys, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "configRequiredKeys",
        "modifiedKeys": ['configRequiredKeys'],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file required keys",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file required keys error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file required keys error"
    }
