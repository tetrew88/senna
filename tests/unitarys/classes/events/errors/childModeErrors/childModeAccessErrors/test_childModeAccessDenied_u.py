"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeAccessErrors.childModeAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeAccessDenied
    target = ChildModeTarget()
    mothers = (ChildModeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "childModeAccessError",
        "event": "child mode access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of child mode access denied error",
        "classDescription": "class contained all basic information/functinality of a child mode access denied error"
    }
