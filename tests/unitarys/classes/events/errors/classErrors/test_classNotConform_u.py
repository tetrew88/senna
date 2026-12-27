"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_classNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassNotConform
    target = MainClassTarget()
    mothers = (ClassError,)
    defaultValues = {
        "eventType": "classError",
        "event": "class not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of class not conform error",
        "classDescription": "class contained all basic information/functinality of a class not conform error"
    }
