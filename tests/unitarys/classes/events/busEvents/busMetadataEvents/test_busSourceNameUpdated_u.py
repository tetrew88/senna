"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSourceNameUpdated
    target = BusTarget()
    mothers = (BusMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "busMetadataEvent",
        "event": "bus source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus source name updated event",
        "classDescription": "class contained all basic information/functinality of a bus source name updated event"
    }
