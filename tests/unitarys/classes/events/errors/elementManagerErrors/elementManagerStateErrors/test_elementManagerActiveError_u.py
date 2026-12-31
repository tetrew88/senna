"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerActiveError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateError",
        "event": "element manager active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element manager active error",
        "classDescription": "class contained all basic information/functinality of an element manager active error"
    }