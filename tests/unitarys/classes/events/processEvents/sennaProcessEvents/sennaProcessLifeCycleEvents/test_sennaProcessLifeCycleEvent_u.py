"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessLifeCycleEvent
    target = SennaProcessTarget()
    mothers = (ProcessLifeCycleEvent, SennaProcessEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process life cycle event",
        "classDescription": "class contained all basic information/functinality of a senna process life cycle event"
    }
