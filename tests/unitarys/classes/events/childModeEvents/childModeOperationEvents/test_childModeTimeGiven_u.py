"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeOperationEvents.childModeTimeGiven import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeTimeGiven_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeTimeGiven

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeTimeGiven
    target = ChildModeTarget()
    mothers = (ChildModeOperationEvent,)
    defaultValues = {
        "childModeAction": "giveTime",
        "eventType": "childModeOperationEvent",
        "event": "child mode time given",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode time given event",
        "classDescription": "class contained all basic information/functinality of a child mode time given event"
    }
