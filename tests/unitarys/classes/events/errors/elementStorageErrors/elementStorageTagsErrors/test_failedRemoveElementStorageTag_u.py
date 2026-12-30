"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.failedRemoveElementStorageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveElementStorageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveElementStorageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveElementStorageTag
    target = ElementStorageTarget()
    mothers = (ElementStorageTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "elementStorageTagsError",
        "event": "failed remove element storage tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove element storage tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove element storage tag error"
    }