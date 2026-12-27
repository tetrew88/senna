"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockagePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockagePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockagePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockagePriorityChanged
    target = SystemStockageTarget()
    mothers = (SystemComponentPriorityChanged, FolderPriorityChanged, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage priority changed event",
        "classDescription": "class contained all basic information/functinality of a system stockage priority changed event"
    }
