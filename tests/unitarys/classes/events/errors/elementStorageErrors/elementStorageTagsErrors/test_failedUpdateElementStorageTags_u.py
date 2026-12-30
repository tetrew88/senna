"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedUpdateElementStorageTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageTags
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "elementStorageTagsError",
        "event": "failed update element storage tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage tags error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage tags error"
    }