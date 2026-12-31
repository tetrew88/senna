"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerOperationEvent
    target = ElementManagerTarget()
    mothers = (ElementManagerEvent,)
    defaultValues = {
        "elementManagerAction": "",
        "eventType": "elementManagerOperationEvent",
        "event": "element manager operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager operation event",
        "classDescription": "class contained all basic information/functinality of all element manager operation event of the core"
    }