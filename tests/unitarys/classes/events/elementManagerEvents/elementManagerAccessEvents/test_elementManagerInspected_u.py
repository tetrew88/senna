"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerInspected
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "elementManagerAccessEvent",
        "event": "element manager inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager inspected event",
        "classDescription": "class contained all basic information/functinality of an element manager inspected event"
    }