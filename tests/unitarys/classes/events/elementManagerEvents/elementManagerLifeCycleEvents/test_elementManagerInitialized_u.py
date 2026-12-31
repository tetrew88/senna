"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerInitialized
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager initialized event",
        "classDescription": "class contained all basic information/functinality of an element manager initialized event"
    }