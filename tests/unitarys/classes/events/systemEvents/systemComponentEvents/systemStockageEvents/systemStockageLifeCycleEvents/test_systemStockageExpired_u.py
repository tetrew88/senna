"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageExpired
    target = SystemStockageTarget()
    mothers = (SystemComponentExpired, FolderExpired, SystemStockageLifeCycleEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage expired event",
        "classDescription": "class contained all basic information/functinality of a system stockage expired event"
    }
