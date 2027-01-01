"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorTagsEvents.measureMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorTagsUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorTagsUpdated, MeasureMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "measureMonitorTagsEvent",
        "event": "measure monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor tags updated event"
    }