"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageError
    target = ElementStorageTarget()
    mothers = (ElementStorageEvent, ClassError)
    defaultValues = {
        "eventType": "elementStorageError",
        "event": "element storage error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage error",
        "classDescription": "class contained all basic information/functinality of all element storage error of the core"
    }