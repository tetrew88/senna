"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerLifeCycleEvent
    target = ElementManagerTarget()
    mothers = (ClassLifeCycleEvent, ElementManagerEvent)
    defaultValues = {
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager life cycle event",
        "classDescription": "class contained all basic information/functinality of an element manager life cycle event"
    }