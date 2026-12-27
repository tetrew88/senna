"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileSourceName
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileSourceName, ConfigFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "configFileMetadataError",
        "event": "failed update config file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update config file source name error"
    }
