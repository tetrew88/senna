"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageTagsUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentTagsUpdated, FolderTagsUpdated, SystemStockageTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "systemStockageTagsEvent",
        "event": "system stockage tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage tags updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage tags updated event"
    }
