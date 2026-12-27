"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedUpdateRamTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamTags
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageTags, RamTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "ramTagsError",
        "event": "failed update ram tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram tags error",
        "classDescription": "class contained all basic information/functinality of a failed update ram tags error"
    }
