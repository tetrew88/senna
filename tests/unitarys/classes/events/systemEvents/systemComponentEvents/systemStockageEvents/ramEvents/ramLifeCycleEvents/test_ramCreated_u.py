"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamCreated
    target = RamTarget()
    mothers = (SystemStockageCreated, RamLifeCycleEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram created event",
        "classDescription": "class contained all basic information/functinality of a ram created event"
    }
