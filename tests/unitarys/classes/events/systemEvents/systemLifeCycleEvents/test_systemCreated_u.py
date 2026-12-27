"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemCreated
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system created event",
        "classDescription": "class contained all basic information/functinality of a system created event"
    }
