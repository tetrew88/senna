"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageSourceName
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "elementStorageMetadataError",
        "event": "failed update element storage source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage source name error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage source name error"
    }