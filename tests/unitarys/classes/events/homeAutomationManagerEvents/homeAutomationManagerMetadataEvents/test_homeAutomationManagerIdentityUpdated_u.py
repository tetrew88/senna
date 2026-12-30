"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerIdentityUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "homeAutomationManagerMetadataEvent",
        "event": "home automation manager identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager identity updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager identity updated event"
    }