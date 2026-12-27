"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.systemStockageExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageExpiredError
    target = SystemStockageTarget()
    mothers = (SystemComponentExpiredError, FolderExpiredError, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "system stockage expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of system stockage expired error",
        "classDescription": "class contained all basic information/functinality of a system stockage expired error"
    }
