"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.untreatedErrorEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_untreatedErrorEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UntreatedErrorEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UntreatedErrorEnded
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "untreated error ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of untreated error ended event",
        "classDescription": "class contained all basic information/functinality of an untreated error ended event"
    }
