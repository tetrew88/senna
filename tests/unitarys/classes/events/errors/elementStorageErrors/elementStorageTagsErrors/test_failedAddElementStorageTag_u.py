"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedAddElementStorageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddElementStorageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddElementStorageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddElementStorageTag
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "elementStorageTagsError",
        "event": "failed add element storage tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add element storage tag error",
        "classDescription": "class contained all basic information/functinality of a failed add element storage tag error"
    }