"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerExpired
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager expired event",
        "classDescription": "class contained all basic information/functinality of an element manager expired event"
    }