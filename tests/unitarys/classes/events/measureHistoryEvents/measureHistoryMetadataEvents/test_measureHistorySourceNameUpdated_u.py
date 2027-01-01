"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistorySourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistorySourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistorySourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistorySourceNameUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "measureHistoryMetadataEvent",
        "event": "measure history source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history source name updated event",
        "classDescription": "class contained all basic information/functinality of a measure history source name updated event"
    }
