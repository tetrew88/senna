"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUsageNormalized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageUsageNormalized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageUsageNormalized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageUsageNormalized
    target = SystemStockageTarget()
    mothers = (SystemStockageStateEvent,)
    defaultValues = {
        "stateName": "stockageUsagePercentage",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage usage normalized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage usage normalized event",
        "classDescription": "class contained all basic information/functinality of a system stockage usage normalized event"
    }
