"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostMetadataEvent
    target = SennaHostTarget()
    mothers = (HostMetadataEvent, SennaHostEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "sennaHostMetadataEvent",
        "event": "senna host metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host metadata event",
        "classDescription": "class contained all basic information/functinality of a senna host metadata event"
    }
