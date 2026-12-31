"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerExpiredError
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleError,)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "element manager expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of element manager expired error",
        "classDescription": "class contained all basic information/functinality of an element manager expired error"
    }