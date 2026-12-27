"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemLifeCycleEvents.systemRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemRefreshed
    target = SystemTarget()
    mothers = (SystemLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemLifeCycleEvent",
        "event": "system refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system refreshed event",
        "classDescription": "class contained all basic information/functinality of a system refreshed event"
    }
