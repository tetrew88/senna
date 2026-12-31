"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerConformityChecked
    target = ElementManagerTarget()
    mothers = (ElementManagerStateChanged,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateEvent",
        "event": "element manager conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager conformity checked event",
        "classDescription": "class contained all basic information/functinality of an element manager conformity checked event"
    }