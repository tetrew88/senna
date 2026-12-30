"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageIdentity
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "elementStorageMetadataError",
        "event": "failed update element storage identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage identity error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage identity error"
    }