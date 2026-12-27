"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileDescription
    target = JsonFileTarget()
    mothers = (FailedUpdateFileDescription, JsonFileMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "jsonFileMetadataError",
        "event": "failed update json file description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file description error",
        "classDescription": "class contained all basic information/functinality of a failed update json file description error"
    }
