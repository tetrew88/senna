"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerLifeCycleErrors.elementManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerLifeCycleError
    target = ElementManagerTarget()
    mothers = (ClassLifeCycleError, ElementManagerError)
    defaultValues = {
        "eventType": "elementManagerLifeCycleError",
        "event": "element manager life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager life cycle error",
        "classDescription": "class contained all basic information/functinality of all element manager life cycle error of the core"
    }