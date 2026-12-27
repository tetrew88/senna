"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageTagsErrors.systemStockageTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTagsError
    target = SystemStockageTarget()
    mothers = (SystemComponentTagsError, FolderTagsError, SystemStockageError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemStockageTagsError",
        "event": "system stockage tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system stockage tags error",
        "classDescription": "class contained all basic information/functinality of a system stockage tags error"
    }
