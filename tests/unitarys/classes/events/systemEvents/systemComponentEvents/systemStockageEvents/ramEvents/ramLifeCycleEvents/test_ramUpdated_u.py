"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamUpdated
    target = RamTarget()
    mothers = (SystemStockageUpdated, RamLifeCycleEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram updated event",
        "classDescription": "class contained all basic information/functinality of a ram updated event"
    }
