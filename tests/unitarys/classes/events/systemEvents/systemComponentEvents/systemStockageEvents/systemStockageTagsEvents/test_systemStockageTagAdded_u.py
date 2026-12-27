"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTagAdded
    target = SystemStockageTarget()
    mothers = (SystemComponentTagAdded, FolderTagAdded, SystemStockageTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "systemStockageTagsEvent",
        "event": "system stockage tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tag added event",
        "classDescription": "class contained all basic information/functinality of a system stockage tag added event"
    }
