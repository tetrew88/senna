"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageNotConform
    target = ElementStorageTarget()
    mothers = (ClassNotConform, ElementStorageError)
    defaultValues = {
        "eventType": "elementStorageError",
        "event": "element storage not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of element storage not conform error",
        "classDescription": "class contained all basic information/functinality of an element storage not conform error"
    }