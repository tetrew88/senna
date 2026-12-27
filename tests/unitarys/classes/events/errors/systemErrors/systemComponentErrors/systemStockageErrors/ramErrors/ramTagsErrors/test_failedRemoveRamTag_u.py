"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedRemoveRamTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveRamTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveRamTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveRamTag
    target = RamTarget()
    mothers = (FailedRemoveSystemStockageTag, RamTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "ramTagsError",
        "event": "failed remove ram tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove ram tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove ram tag error"
    }
