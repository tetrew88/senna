"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerTagsErrors.elementManagerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTagsError
    target = ElementManagerTarget()
    mothers = (ClassTagsError, ElementManagerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "elementManagerTagsError",
        "event": "element manager tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager tags error",
        "classDescription": "class contained all basic information/functinality of all element manager tags error of the core"
    }