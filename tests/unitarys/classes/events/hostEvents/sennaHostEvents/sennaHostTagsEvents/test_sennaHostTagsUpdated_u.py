"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostTagsEvents.sennaHostTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostTagsUpdated
    target = SennaHostTarget()
    mothers = (HostTagsUpdated, SennaHostTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "sennaHostTagsEvent",
        "event": "senna host tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host tags updated event",
        "classDescription": "class contained all basic information/functinality of a senna host tags updated event"
    }
