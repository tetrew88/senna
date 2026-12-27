"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageStateEvents.systemStockageActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageActivated
    target = SystemStockageTarget()
    mothers = (SystemComponentActivated, FolderActivated, SystemStockageStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStockageStateEvent",
        "event": "system stockage activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage activated event",
        "classDescription": "class contained all basic information/functinality of a system stockage activated event"
    }
