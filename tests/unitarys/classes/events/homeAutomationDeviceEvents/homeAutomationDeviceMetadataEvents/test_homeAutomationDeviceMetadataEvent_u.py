"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceMetadataEvent
    target = HomeAutomationDeviceTarget()
    mothers = (ClassMetadataEvent, HomeAutomationDeviceEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceMetadataEvent",
        "event": "home automation device metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device metadata event",
        "classDescription": "class contained all basic information/functinality of a home automation device metadata event"
    }
