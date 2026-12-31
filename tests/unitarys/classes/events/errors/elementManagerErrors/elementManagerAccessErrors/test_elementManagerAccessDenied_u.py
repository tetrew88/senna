"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.elementManagerAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerAccessDenied
    target = ElementManagerTarget()
    mothers = (ElementManagerAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "elementManagerAccessError",
        "event": "element manager access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of element manager access denied error",
        "classDescription": "class contained all basic information/functinality of an element manager access denied error"
    }