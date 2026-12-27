"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageCreated
    target = SystemStockageTarget()
    mothers = (SystemComponentCreated, FolderCreated, SystemStockageLifeCycleEvent)
    defaultValues = {
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage created event",
        "classDescription": "class contained all basic information/functinality of a system stockage created event"
    }
