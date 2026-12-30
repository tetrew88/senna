"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueSourceNameUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "homeAutomationDeviceValueMetadataEvent",
        "event": "home automation device value source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value source name updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value source name updated event"
    }
