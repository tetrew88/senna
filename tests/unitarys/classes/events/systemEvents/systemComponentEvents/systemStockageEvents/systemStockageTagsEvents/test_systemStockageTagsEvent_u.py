"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTagsEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentTagsEvent, FolderTagsEvent, SystemStockageEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "systemStockageTagsEvent",
        "event": "system stockage tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tags event",
        "classDescription": "class contained all basic information/functinality of a system stockage tags event"
    }
