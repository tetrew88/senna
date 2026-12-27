"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileIdentity
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileIdentity, FailedUpdateConfigFileIdentity, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file identity error"
    }
