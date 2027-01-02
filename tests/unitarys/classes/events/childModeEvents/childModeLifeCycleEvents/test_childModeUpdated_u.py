"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeUpdated
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode updated event",
        "classDescription": "class contained all basic information/functinality of a child mode updated event"
    }
