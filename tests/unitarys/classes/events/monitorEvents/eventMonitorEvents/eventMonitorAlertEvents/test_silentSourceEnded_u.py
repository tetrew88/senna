"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_silentSourceEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SilentSourceEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SilentSourceEnded
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "silent source ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of silent source ended event",
        "classDescription": "class contained all basic information/functinality of a silent source ended event"
    }
