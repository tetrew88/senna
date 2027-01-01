"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryDescriptionUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "measureHistoryMetadataEvent",
        "event": "measure history description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history description updated event",
        "classDescription": "class contained all basic information/functinality of a measure history description updated event"
    }
