"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerOperationEvents.elementManagerOpened import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerOpened_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerOpened

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerOpened
    target = ElementManagerTarget()
    mothers = (ElementManagerOperationEvent,)
    defaultValues = {
        "elementManagerAction": "open",
        "eventType": "elementManagerOperationEvent",
        "event": "element manager opened",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager opened event",
        "classDescription": "class contained all basic information/functinality of an element manager opened event"
    }