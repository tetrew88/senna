"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramTagsErrors.ramTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTagsError
    target = RamTarget()
    mothers = (SystemStockageTagsError, RamError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "ramTagsError",
        "event": "ram tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram tags error",
        "classDescription": "class contained all basic information/functinality of a ram tags error"
    }
