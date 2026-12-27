"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileSourceName
    target = JsonFileTarget()
    mothers = (FailedUpdateFileSourceName, JsonFileMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "jsonFileMetadataError",
        "event": "failed update json file source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file source name error",
        "classDescription": "class contained all basic information/functinality of a failed update json file source name error"
    }
