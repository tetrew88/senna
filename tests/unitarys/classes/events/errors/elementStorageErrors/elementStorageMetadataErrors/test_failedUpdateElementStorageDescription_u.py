"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageDescription
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "elementStorageMetadataError",
        "event": "failed update element storage description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage description error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage description error"
    }