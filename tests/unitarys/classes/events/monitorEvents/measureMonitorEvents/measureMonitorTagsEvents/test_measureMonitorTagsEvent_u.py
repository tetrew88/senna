"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTagsEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorTagsEvent, MeasureMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "measureMonitorTagsEvent",
        "event": "measure monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor tags event",
        "classDescription": "class contained all basic information/functinality of a measure monitor tags event"
    }