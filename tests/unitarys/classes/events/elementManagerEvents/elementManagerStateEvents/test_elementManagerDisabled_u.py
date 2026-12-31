"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerDisabled
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateEvent",
        "event": "element manager disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager disabled event",
        "classDescription": "class contained all basic information/functinality of an element manager disabled event"
    }