"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryIdentityUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "measureHistoryMetadataEvent",
        "event": "measure history identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history identity updated event",
        "classDescription": "class contained all basic information/functinality of a measure history identity updated event"
    }
