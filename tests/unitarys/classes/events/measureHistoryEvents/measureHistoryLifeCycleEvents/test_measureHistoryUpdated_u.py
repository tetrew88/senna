"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history updated event",
        "classDescription": "class contained all basic information/functinality of a measure history updated event"
    }
