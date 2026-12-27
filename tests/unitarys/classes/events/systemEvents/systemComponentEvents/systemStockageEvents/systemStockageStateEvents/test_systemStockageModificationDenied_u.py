"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageModificationDenied
    target = SystemStockageTarget()
    mothers = (SystemComponentModificationDenied, FolderModificationDenied, SystemStockageStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of system stockage modification denied event",
        "classDescription": "class contained all basic information/functinality of a system stockage modification denied event"
    }
