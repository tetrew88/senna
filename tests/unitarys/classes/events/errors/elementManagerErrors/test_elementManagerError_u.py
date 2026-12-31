"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerError
    target = ElementManagerTarget()
    mothers = (ElementManagerEvent, ClassError)
    defaultValues = {
        "eventType": "elementManagerError",
        "event": "element manager error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager error",
        "classDescription": "class contained all basic information/functinality of all element manager error of the core"
    }