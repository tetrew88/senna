"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessInitialized
    target = SennaProcessTarget()
    mothers = (ProcessInitialized, SennaProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process initialized event",
        "classDescription": "class contained all basic information/functinality of a senna process initialized event"
    }
