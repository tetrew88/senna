"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessExpired
    target = SennaProcessTarget()
    mothers = (ProcessExpired, SennaProcessLifeCycleEvent)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleEvent",
        "event": "senna process expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process expired event",
        "classDescription": "class contained all basic information/functinality of a senna process expired event"
    }
