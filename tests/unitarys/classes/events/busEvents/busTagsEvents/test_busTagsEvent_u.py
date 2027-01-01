"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busTagsEvents.busTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTagsEvent
    target = BusTarget()
    mothers = (ClassTagsEvent, BusEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "busTagsEvent",
        "event": "bus tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus tags event",
        "classDescription": "class contained all basic information/functinality of a bus tags event"
    }
