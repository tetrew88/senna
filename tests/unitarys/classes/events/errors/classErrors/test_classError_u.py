"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassError
    target = MainClassTarget()
    mothers = (ClassEvent, Error)
    defaultValues = {
        "eventType": "classError",
        "event": "class error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of class error",
        "classDescription": "class contained all basic information/functinality of all class error of the core"
    }
