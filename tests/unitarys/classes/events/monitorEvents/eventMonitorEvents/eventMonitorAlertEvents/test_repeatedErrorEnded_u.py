"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.repeatedErrorEnded import *
from tests.commons.commonTargetEventTests_u import *

class Test_repeatedErrorEnded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RepeatedErrorEnded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RepeatedErrorEnded
    target = EventMonitorTarget()
    mothers = (EventMonitorAlertEvent,)
    defaultValues = {
        "alertName": "",
        "alertEventName": "",
        "alertSourceName": "",
        "alertEventCount": 0,
        "eventType": "eventMonitorAlertEvent",
        "event": "repeated error ended",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of repeated error ended event",
        "classDescription": "class contained all basic information/functinality of a repeated error ended event"
    }
