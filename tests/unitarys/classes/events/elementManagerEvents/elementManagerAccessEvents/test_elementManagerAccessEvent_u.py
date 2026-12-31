"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerAccessEvents.elementManagerAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerAccessEvent
    target = ElementManagerTarget()
    mothers = (ClassAccessEvent, ElementManagerEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementManagerAccessEvent",
        "event": "element manager access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager access event",
        "classDescription": "class contained all basic information/functinality of an element manager access event"
    }