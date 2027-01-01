"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTagAdded
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "measureHistoryTagsEvent",
        "event": "measure history tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tag added event",
        "classDescription": "class contained all basic information/functinality of a measure history tag added event"
    }
