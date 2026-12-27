"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageInitialized
    target = SystemStockageTarget()
    mothers = (SystemComponentInitialized, FolderInitialized, SystemStockageLifeCycleEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage initialized event",
        "classDescription": "class contained all basic information/functinality of a system stockage initialized event"
    }
