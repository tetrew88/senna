"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerEvent
    target = ElementManagerTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "elementManagerEvent",
        "event": "element manager event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager event",
        "classDescription": "class contained all basic information/functinality of all element manager event of the core"
    }