"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceIdentityUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "homeAutomationDeviceMetadataEvent",
        "event": "home automation device identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device identity updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device identity updated event"
    }
