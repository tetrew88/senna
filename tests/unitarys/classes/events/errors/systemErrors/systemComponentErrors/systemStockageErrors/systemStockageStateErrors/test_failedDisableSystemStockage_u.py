"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedDisableSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedDisableSystemComponent, FailedDisableFolder, SystemStockageStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateError",
        "event": "failed disable system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed disable system stockage error"
    }
