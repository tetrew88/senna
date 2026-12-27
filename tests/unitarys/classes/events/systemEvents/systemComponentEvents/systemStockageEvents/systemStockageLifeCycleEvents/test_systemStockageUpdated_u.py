"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentUpdated, FolderUpdated, SystemStockageLifeCycleEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage updated event"
    }
