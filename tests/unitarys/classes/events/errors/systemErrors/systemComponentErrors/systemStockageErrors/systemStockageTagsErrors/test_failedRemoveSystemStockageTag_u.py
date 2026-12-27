"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedRemoveSystemStockageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSystemStockageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSystemStockageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSystemStockageTag
    target = SystemStockageTarget()
    mothers = (FailedRemoveSystemComponentTag, FailedRemoveFolderTag, SystemStockageTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "systemStockageTagsError",
        "event": "failed remove system stockage tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove system stockage tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove system stockage tag error"
    }
