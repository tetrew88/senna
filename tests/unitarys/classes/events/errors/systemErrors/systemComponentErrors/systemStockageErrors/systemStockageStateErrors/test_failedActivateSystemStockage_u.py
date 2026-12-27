"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStateErrors.failedActivateSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedActivateSystemComponent, FailedActivateFolder, SystemStockageStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateError",
        "event": "failed activate system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed activate system stockage error"
    }
