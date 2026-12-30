"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueDescriptionUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "homeAutomationDeviceValueMetadataEvent",
        "event": "home automation device value description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value description updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value description updated event"
    }
