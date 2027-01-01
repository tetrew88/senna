"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTagRemoved
    target = MeasureMonitorTarget()
    mothers = (MonitorTagRemoved, MeasureMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "measureMonitorTagsEvent",
        "event": "measure monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a measure monitor tag removed event"
    }