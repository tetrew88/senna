"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTagRemoved
    target = SennaHostTarget()
    mothers = (HostTagRemoved, SennaHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "sennaHostTagsEvent",
        "event": "senna host tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host tag removed event",
        "classDescription": "class contained all basic information/functinality of a senna host tag removed event"
    }
