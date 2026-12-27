"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileMetadataErrors.failedUpdateConfigFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileIdentity
    target = ConfigFileTarget()
    mothers = (FailedUpdateFileIdentity, ConfigFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "configFileMetadataError",
        "event": "failed update config file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update config file identity error"
    }
