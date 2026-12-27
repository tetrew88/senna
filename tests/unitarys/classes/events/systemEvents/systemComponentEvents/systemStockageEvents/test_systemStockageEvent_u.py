"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentEvent, FolderEvent)
    defaultValues = {
        "eventType": "systemStockageEvent",
        "event": "system stockage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage event",
        "classDescription": "class contained all basic information/functinality of all system stockage event of the core"
    }
