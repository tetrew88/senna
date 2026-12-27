"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentRefreshed
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component refreshed event",
        "classDescription": "class contained all basic information/functinality of a system component refreshed event"
    }
