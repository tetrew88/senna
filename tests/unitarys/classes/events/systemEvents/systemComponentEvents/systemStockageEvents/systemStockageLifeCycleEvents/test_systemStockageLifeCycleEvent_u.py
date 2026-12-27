"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageLifeCycleEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentLifeCycleEvent, FolderLifeCycleEvent, SystemStockageEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage life cycle event",
        "classDescription": "class contained all basic information/functinality of a system stockage life cycle event"
    }
