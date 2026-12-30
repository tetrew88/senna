"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerExtraDataUpdated
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "homeAutomationManagerMetadataEvent",
        "event": "home automation manager extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager extra data updated event",
        "classDescription": "class contained all basic information/functinality of a home automation manager extra data updated event"
    }