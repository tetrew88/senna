"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTagAdded
    target = MeasureMonitorTarget()
    mothers = (MonitorTagAdded, MeasureMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "measureMonitorTagsEvent",
        "event": "measure monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a measure monitor tag added event"
    }