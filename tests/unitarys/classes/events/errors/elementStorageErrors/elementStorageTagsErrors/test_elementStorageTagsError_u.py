"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageTagsErrors.elementStorageTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageTagsError
    target = ElementStorageTarget()
    mothers = (ClassTagsError, ElementStorageError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "elementStorageTagsError",
        "event": "element storage tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage tags error",
        "classDescription": "class contained all basic information/functinality of all element storage tags error of the core"
    }