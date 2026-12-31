"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerPriorityError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "elementManagerStateError",
        "event": "element manager priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element manager priority error",
        "classDescription": "class contained all basic information/functinality of an element manager priority error"
    }