"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageUnlocked
    target = SystemStockageTarget()
    mothers = (SystemComponentUnlocked, FolderUnlocked, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage unlocked event",
        "classDescription": "class contained all basic information/functinality of a system stockage unlocked event"
    }
