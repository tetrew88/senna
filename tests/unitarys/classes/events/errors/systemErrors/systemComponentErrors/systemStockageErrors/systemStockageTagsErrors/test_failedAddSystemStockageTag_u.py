"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedAddSystemStockageTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSystemStockageTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSystemStockageTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSystemStockageTag
    target = SystemStockageTarget()
    mothers = (FailedAddSystemComponentTag, FailedAddFolderTag, SystemStockageTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "systemStockageTagsError",
        "event": "failed add system stockage tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add system stockage tag error",
        "classDescription": "class contained all basic information/functinality of a failed add system stockage tag error"
    }
