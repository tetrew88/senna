"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTagRemoved
    target = BusTarget()
    mothers = (BusTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "busTagsEvent",
        "event": "bus tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus tag removed event",
        "classDescription": "class contained all basic information/functinality of a bus tag removed event"
    }
