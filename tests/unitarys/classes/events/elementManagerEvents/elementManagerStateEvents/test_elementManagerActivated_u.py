"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerActivated
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateEvent",
        "event": "element manager activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager activated event",
        "classDescription": "class contained all basic information/functinality of an element manager activated event"
    }