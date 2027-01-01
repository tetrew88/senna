"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryLifeCycleEvents.measureHistoryCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryCreated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryLifeCycleEvent,)
    defaultValues = {
        "eventType": "measureHistoryLifeCycleEvent",
        "event": "measure history created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history created event",
        "classDescription": "class contained all basic information/functinality of a measure history created event"
    }
