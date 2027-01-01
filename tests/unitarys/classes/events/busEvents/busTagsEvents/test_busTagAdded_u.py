"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTagAdded
    target = BusTarget()
    mothers = (BusTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "busTagsEvent",
        "event": "bus tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus tag added event",
        "classDescription": "class contained all basic information/functinality of a bus tag added event"
    }
