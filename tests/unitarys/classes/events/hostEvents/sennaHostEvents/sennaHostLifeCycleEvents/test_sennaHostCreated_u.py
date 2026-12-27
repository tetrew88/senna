"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostLifeCycleEvents.sennaHostCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostCreated
    target = SennaHostTarget()
    mothers = (HostCreated, SennaHostLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaHostLifeCycleEvent",
        "event": "senna host created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host created event",
        "classDescription": "class contained all basic information/functinality of a senna host created event"
    }
