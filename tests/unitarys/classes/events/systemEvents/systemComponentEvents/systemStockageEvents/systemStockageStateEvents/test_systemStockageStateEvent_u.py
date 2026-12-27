"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageStateEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentStateEvent, FolderStateEvent, SystemStockageEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage state event",
        "classDescription": "class contained all basic information/functinality of a system stockage state event"
    }
