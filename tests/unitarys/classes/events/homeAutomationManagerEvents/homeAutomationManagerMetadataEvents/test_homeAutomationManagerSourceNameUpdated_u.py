"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerSourceNameUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "homeAutomationManagerMetadataEvent",
        "event": "home automation manager source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager source name updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager source name updated event"
    }