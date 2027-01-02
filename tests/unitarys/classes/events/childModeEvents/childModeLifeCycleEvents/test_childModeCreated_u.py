"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeLifeCycleEvents.childModeCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeCreated
    target = ChildModeTarget()
    mothers = (ChildModeLifeCycleEvent,)
    defaultValues = {
        "eventType": "childModeLifeCycleEvent",
        "event": "child mode created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode created event",
        "classDescription": "class contained all basic information/functinality of a child mode created event"
    }
