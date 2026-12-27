"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.failedUpdateSystemStockageTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageTags
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentTags, FailedUpdateFolderTags, SystemStockageTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "systemStockageTagsError",
        "event": "failed update system stockage tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage tags error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage tags error"
    }
