"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageLocked
    target = SystemStockageTarget()
    mothers = (SystemComponentLocked, FolderLocked, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage locked event",
        "classDescription": "class contained all basic information/functinality of a system stockage locked event"
    }
