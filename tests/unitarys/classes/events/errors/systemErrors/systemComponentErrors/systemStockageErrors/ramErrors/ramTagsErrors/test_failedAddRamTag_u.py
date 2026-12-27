"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.failedAddRamTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddRamTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddRamTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddRamTag
    target = RamTarget()
    mothers = (FailedAddSystemStockageTag, RamTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "ramTagsError",
        "event": "failed add ram tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add ram tag error",
        "classDescription": "class contained all basic information/functinality of a failed add ram tag error"
    }
