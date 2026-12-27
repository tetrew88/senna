"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleEvent,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleEvent",
        "event": "system component updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component updated event",
        "classDescription": "class contained all basic information/functinality of a system component updated event"
    }
