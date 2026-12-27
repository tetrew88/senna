"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageDisabled
    target = SystemStockageTarget()
    mothers = (SystemComponentDisabled, FolderDisabled, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage disabled event",
        "classDescription": "class contained all basic information/functinality of a system stockage disabled event"
    }
