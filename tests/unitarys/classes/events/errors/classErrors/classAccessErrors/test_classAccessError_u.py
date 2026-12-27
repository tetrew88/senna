"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classAccessErrors.classAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassAccessError
    target = MainClassTarget()
    mothers = (ClassAccessEvent, ClassError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "classAccessError",
        "event": "class access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of class access error",
        "classDescription": "class contained all basic information/functinality of all class access error of the core"
    }
