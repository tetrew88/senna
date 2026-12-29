"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorDetected import *
from tests.commons.commonTargetEventTests_u import *

class Test_repeatedErrorDetected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RepeatedErrorDetected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RepeatedErrorDetected
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "repeated error detected",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of repeated error detected event",
        "classDescription": "class contained all basic information/functinality of a repeated error detected event"
    }
