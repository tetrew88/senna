"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerCreated
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager created event",
        "classDescription": "class contained all basic information/functinality of an element manager created event"
    }