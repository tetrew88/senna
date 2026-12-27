"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageAlmostFull import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageAlmostFull_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageAlmostFull

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageAlmostFull
    target = SystemStockageTarget()
    mothers = (SystemStockageStateEvent,)
    defaultValues = {
        "stateName": "stockageUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage almost full",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of system stockage almost full event",
        "classDescription": "class contained all basic information/functinality of a system stockage almost full event"
    }
