"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileDescription
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileDescription, FailedUpdateConfigFileDescription, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file description error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file description error"
    }
