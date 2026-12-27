"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTagRemoved
    target = SystemStockageTarget()
    mothers = (SystemComponentTagRemoved, FolderTagRemoved, SystemStockageTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "systemStockageTagsEvent",
        "event": "system stockage tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tag removed event",
        "classDescription": "class contained all basic information/functinality of a system stockage tag removed event"
    }
