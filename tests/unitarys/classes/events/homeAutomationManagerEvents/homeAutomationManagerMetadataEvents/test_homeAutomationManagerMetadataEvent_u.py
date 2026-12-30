"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerMetadataEvent
    target = HomeAutomationManagerTarget()
    mothers = (ClassMetadataEvent, HomeAutomationManagerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "homeAutomationManagerMetadataEvent",
        "event": "home automation manager metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager metadata event",
        "classDescription": "class contained all basic information/functinality of a home automation manager metadata event"
    }