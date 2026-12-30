"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.elementStorageExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageExpiredError
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "element storage expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of element storage expired error",
        "classDescription": "class contained all basic information/functinality of an element storage expired error"
    }