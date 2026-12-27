"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTagAdded
    target = SennaHostTarget()
    mothers = (HostTagAdded, SennaHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "sennaHostTagsEvent",
        "event": "senna host tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host tag added event",
        "classDescription": "class contained all basic information/functinality of a senna host tag added event"
    }
