"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageLifeCycleError
    target = ElementStorageTarget()
    mothers = (ClassLifeCycleError, ElementStorageError)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "element storage life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage life cycle error",
        "classDescription": "class contained all basic information/functinality of all element storage life cycle error of the core"
    }