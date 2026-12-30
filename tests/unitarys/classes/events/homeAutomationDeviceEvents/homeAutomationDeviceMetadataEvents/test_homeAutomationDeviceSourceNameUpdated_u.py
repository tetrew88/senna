"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceSourceNameUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "homeAutomationDeviceMetadataEvent",
        "event": "home automation device source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device source name updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device source name updated event"
    }
