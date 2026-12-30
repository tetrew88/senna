"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerDescriptionUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "homeAutomationManagerMetadataEvent",
        "event": "home automation manager description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager description updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager description updated event"
    }