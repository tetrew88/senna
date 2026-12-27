"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemUpdated
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system updated event",
        "classDescription": "class contained all basic information/functinality of a system updated event"
    }
