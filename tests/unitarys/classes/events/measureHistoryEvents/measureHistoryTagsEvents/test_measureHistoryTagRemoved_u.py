"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTagRemoved
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "measureHistoryTagsEvent",
        "event": "measure history tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tag removed event",
        "classDescription": "class contained all basic information/functinality of a measure history tag removed event"
    }
