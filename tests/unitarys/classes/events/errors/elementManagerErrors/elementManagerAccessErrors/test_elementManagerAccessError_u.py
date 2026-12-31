"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerAccessError
    target = ElementManagerTarget()
    mothers = (ClassAccessError, ElementManagerError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementManagerAccessError",
        "event": "element manager access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of element manager access error",
        "classDescription": "class contained all basic information/functinality of all element manager access error of the core"
    }