"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationDeviceEvents.homeAutomationDeviceMetadataEvents.homeAutomationDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationDeviceExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationDeviceExtraDataUpdated
    target = HomeAutomationDeviceTarget()
    mothers = (HomeAutomationDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "homeAutomationDeviceMetadataEvent",
        "event": "home automation device extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation device extra data updated event",
        "classDescription": "class contained all basic information/functinality of a home automation device extra data updated event"
    }
