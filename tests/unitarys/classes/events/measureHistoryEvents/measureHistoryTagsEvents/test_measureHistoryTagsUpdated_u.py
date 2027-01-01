"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryTagsEvents.measureHistoryTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryTagsUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "measureHistoryTagsEvent",
        "event": "measure history tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history tags updated event",
        "classDescription": "class contained all basic information/functinality of a measure history tags updated event"
    }
