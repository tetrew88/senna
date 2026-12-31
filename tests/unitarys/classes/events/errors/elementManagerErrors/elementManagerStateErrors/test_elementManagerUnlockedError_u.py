"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerUnlockedError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "elementManagerStateError",
        "event": "element manager unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of element manager unlocked error",
        "classDescription": "class contained all basic information/functinality of an element manager unlocked error"
    }