"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonFileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonFileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonFileIdentity
    target = JsonFileTarget()
    mothers = (FailedUpdateFileIdentity, JsonFileMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "jsonFileMetadataError",
        "event": "failed update json file identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json file identity error",
        "classDescription": "class contained all basic information/functinality of a failed update json file identity error"
    }
