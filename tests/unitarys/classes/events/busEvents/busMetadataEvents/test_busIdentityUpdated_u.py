"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusIdentityUpdated
    target = BusTarget()
    mothers = (BusMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "busMetadataEvent",
        "event": "bus identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus identity updated event",
        "classDescription": "class contained all basic information/functinality of a bus identity updated event"
    }
