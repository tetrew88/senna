"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_classAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassAccessDenied
    target = MainClassTarget()
    mothers = (ClassAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "classAccessError",
        "event": "class access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of class access denied error",
        "classDescription": "class contained all basic information/functinality of a class access denied error"
    }
