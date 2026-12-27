"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageConformityChecked
    target = SystemStockageTarget()
    mothers = (SystemComponentConformityChecked, FolderConformityChecked, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage conformity checked event",
        "classDescription": "class contained all basic information/functinality of a system stockage conformity checked event"
    }
