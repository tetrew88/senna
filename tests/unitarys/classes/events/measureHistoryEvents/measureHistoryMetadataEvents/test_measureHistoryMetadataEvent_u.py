"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryMetadataEvent
    target = MeasureHistoryTarget()
    mothers = (ClassMetadataEvent, MeasureHistoryEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "measureHistoryMetadataEvent",
        "event": "measure history metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history metadata event",
        "classDescription": "class contained all basic information/functinality of a measure history metadata event"
    }
