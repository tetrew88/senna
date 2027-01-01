"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusDescriptionUpdated
    target = BusTarget()
    mothers = (BusMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "busMetadataEvent",
        "event": "bus description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus description updated event",
        "classDescription": "class contained all basic information/functinality of a bus description updated event"
    }
