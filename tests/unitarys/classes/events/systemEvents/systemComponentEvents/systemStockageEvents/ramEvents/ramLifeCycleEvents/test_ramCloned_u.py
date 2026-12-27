"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCloned import *
from tests.commons.commonOperationTests_u import *

class Test_ramCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the RamCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = RamCloned
    target = RamTarget()
    mothers = (SystemStockageCloned, RamLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "ramLifeCycleEvent",
        "event": "ram cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram cloned event",
        "classDescription": "class contained all basic information/functinality of a ram cloned event"
    }
