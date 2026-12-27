"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageRefreshed
    target = SystemStockageTarget()
    mothers = (SystemComponentRefreshed, SystemStockageLifeCycleEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage refreshed event",
        "classDescription": "class contained all basic information/functinality of a system stockage refreshed event"
    }
