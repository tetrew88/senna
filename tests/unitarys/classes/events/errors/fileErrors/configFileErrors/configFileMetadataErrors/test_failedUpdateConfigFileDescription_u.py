"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileDescription
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileDescription, ConfigFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "configFileMetadataError",
        "event": "failed update config file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file description error",
        "classDescription": "class contained all basic information/functinality of a failed update config file description error"
    }
