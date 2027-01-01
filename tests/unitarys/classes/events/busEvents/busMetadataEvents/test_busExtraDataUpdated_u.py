"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusExtraDataUpdated
    target = BusTarget()
    mothers = (BusMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "busMetadataEvent",
        "event": "bus extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus extra data updated event",
        "classDescription": "class contained all basic information/functinality of a bus extra data updated event"
    }
