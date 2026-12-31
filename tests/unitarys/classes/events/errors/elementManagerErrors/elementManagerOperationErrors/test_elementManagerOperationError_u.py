"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerOperationErrors.elementManagerOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerOperationError
    target = ElementManagerTarget()
    mothers = (ElementManagerOperationEvent, ElementManagerError)
    defaultValues = {
        "elementManagerAction": "",
        "eventType": "elementManagerOperationError",
        "event": "element manager operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager operation error",
        "classDescription": "class contained all basic information/functinality of all element manager operation error of the core"
    }