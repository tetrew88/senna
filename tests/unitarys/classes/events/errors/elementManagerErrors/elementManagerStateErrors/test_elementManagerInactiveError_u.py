"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerInactiveError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateError",
        "event": "element manager inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element manager inactive error",
        "classDescription": "class contained all basic information/functinality of an element manager inactive error"
    }