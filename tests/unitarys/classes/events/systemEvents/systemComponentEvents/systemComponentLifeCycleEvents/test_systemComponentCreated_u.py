"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentCreated
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component created event",
        "classDescription": "class contained all basic information/functinality of a system component created event"
    }
