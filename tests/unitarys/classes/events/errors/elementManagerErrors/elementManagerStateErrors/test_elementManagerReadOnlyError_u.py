"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerReadOnlyError
    target = ElementManagerTarget()
    mothers = (ElementManagerStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "elementManagerStateError",
        "event": "element manager read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element manager read only error",
        "classDescription": "class contained all basic information/functinality of an element manager read only error"
    }