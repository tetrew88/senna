"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusMetadataEvent
    target = BusTarget()
    mothers = (ClassMetadataEvent, BusEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "busMetadataEvent",
        "event": "bus metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus metadata event",
        "classDescription": "class contained all basic information/functinality of a bus metadata event"
    }
