"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageLifeCycleEvents.systemStockageCloned import *
from tests.commons.commonOperationTests_u import *

class Test_systemStockageCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = SystemStockageCloned
    target = SystemStockageTarget()
    mothers = (SystemComponentCloned, FolderCloned, SystemStockageLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "systemStockageLifeCycleEvent",
        "event": "system stockage cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage cloned event",
        "classDescription": "class contained all basic information/functinality of a system stockage cloned event"
    }
