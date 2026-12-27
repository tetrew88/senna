"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostUpdated
    target = SennaHostTarget()
    mothers = (HostUpdated, SennaHostLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host updated event",
        "classDescription": "class contained all basic information/functinality of a senna host updated event"
    }
