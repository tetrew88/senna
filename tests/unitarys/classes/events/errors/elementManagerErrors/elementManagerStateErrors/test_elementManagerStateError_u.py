"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.elementManagerStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerStateError
    target = ElementManagerTarget()
    mothers = (ClassStateError, ElementManagerError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "elementManagerStateError",
        "event": "element manager state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager state error",
        "classDescription": "class contained all basic information/functinality of all element manager state error of the core"
    }