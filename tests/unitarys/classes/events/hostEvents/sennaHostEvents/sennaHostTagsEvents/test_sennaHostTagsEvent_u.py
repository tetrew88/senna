"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTagsEvent
    target = SennaHostTarget()
    mothers = (HostTagsEvent, SennaHostEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "sennaHostTagsEvent",
        "event": "senna host tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host tags event",
        "classDescription": "class contained all basic information/functinality of a senna host tags event"
    }
