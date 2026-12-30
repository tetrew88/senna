"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceValueEvents.homeAutomationDeviceValueMetadataEvents.homeAutomationDeviceValueExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceValueExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceValueExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceValueExtraDataUpdated
    target = HomeAutomationDeviceValueTarget()
    mothers = (HomeAutomationDeviceValueMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "homeAutomationDeviceValueMetadataEvent",
        "event": "home automation device value extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device value extra data updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device value extra data updated event"
    }
