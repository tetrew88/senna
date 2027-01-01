"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTagsEvent
    target = MeasureHistoryTarget()
    mothers = (ClassTagsEvent, MeasureHistoryEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "measureHistoryTagsEvent",
        "event": "measure history tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tags event",
        "classDescription": "class contained all basic information/functinality of a measure history tags event"
    }
