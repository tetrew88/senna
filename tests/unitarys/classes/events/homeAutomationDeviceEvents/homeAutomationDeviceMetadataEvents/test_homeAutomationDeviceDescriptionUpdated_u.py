"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceDescriptionUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "homeAutomationDeviceMetadataEvent",
        "event": "home automation device description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device description updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device description updated event"
    }
