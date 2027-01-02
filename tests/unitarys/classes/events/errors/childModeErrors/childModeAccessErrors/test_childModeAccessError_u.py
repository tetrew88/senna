"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeAccessError
    target = ChildModeTarget()
    mothers = (ClassAccessError, ChildModeError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "childModeAccessError",
        "event": "child mode access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of child mode access error",
        "classDescription": "class contained all basic information/functinality of all child mode access error of the core"
    }
