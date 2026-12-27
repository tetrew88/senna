"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentLifeCycleEvent
    target = SystemComponentTarget()
    mothers = (ClassLifeCycleEvent, SystemComponentEvent)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component life cycle event",
        "classDescription": "class contained all basic information/functinality of a system component life cycle event"
    }
