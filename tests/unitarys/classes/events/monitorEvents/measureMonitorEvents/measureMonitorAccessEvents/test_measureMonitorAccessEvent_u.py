"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorAccessEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorAccessEvent, MeasureMonitorEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "measureMonitorAccessEvent",
        "event": "measure monitor access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor access event",
        "classDescription": "class contained all basic information/functinality of a measure monitor access event"
    }