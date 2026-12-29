"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorDetected import *
from tests.commons.commonTargetEventTests_u import *

class Test_untreatedErrorDetected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UntreatedErrorDetected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UntreatedErrorDetected
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "untreated error detected",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of untreated error detected event",
        "classDescription": "class contained all basic information/functinality of an untreated error detected event"
    }
