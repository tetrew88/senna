"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueIdentityUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "homeAutomationDeviceValueMetadataEvent",
        "event": "home automation device value identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value identity updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value identity updated event"
    }
