"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageStateChanged
    target = SystemStockageTarget()
    mothers = (SystemComponentStateChanged, FolderStateChanged, SystemStockageStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage state changed event",
        "classDescription": "class contained all basic information/functinality of a system stockage state changed event"
    }
