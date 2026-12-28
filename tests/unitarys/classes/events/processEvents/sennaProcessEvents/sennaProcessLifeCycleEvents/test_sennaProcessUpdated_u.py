"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessUpdated
    target = SennaProcessTarget()
    mothers = (ProcessUpdated, SennaProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process updated event",
        "classDescription": "class contained all basic information/functinality of a senna process updated event"
    }
