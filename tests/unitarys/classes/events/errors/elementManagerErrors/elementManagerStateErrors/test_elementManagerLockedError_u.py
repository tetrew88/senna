"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerLockedError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateError",
        "event": "element manager locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of element manager locked error",
        "classDescription": "class contained all basic information/functinality of an element manager locked error"
    }