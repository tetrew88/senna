"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueMetadataEvent
    target = HomeAutomationDeviceValueTarget()
    mothers = (ClassMetadataEvent, HomeAutomationDeviceValueEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationDeviceValueMetadataEvent",
        "event": "home automation device value metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value metadata event",
        "classDescription": "class contained all basic information/functinality of a home automation device value metadata event"
    }
