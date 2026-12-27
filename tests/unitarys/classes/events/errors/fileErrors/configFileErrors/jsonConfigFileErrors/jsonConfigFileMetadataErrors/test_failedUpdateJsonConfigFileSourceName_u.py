"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileMetadataErrors.failedUpdateJsonConfigFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileSourceName
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileSourceName, FailedUpdateConfigFileSourceName, JsonConfigFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "jsonConfigFileMetadataError",
        "event": "failed update json config file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file source name error"
    }
