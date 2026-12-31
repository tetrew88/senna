"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager updated event",
        "classDescription": "class contained all basic information/functinality of an element manager updated event"
    }