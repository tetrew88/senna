"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.failedUpdateElementStorageExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageExtraData
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "elementStorageMetadataError",
        "event": "failed update element storage extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage extra data error"
    }