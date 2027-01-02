"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeNotConform
    target = ChildModeTarget()
    mothers = (ClassNotConform, ChildModeError)
    defaultValues = {
        "eventType": "childModeError",
        "event": "child mode not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of child mode not conform error",
        "classDescription": "class contained all basic information/functinality of a child mode not conform error"
    }
