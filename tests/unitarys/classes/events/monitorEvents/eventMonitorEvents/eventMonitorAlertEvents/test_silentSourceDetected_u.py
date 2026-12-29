"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.silentSourceDetected import *
from tests.commons.commonTargetEventTests_u import *

class Test_silentSourceDetected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SilentSourceDetected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SilentSourceDetected
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "silent source detected",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of silent source detected event",
        "classDescription": "class contained all basic information/functinality of a silent source detected event"
    }
