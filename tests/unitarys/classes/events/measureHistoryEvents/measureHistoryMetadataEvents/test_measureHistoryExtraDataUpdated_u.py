"""extra import"""
import unittest

"""core imports"""
from classes.events.measureHistoryEvents.measureHistoryMetadataEvents.measureHistoryExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureHistoryExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistoryExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureHistoryExtraDataUpdated
    target = MeasureHistoryTarget()
    mothers = (MeasureHistoryMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "measureHistoryMetadataEvent",
        "event": "measure history extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure history extra data updated event",
        "classDescription": "class contained all basic information/functinality of a measure history extra data updated event"
    }
