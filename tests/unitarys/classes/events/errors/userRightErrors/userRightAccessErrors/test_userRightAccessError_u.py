"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightAccessError
    target = UserRightTarget()
    mothers = (ClassAccessError, UserRightError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userRightAccessError",
        "event": "user right access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user right access error",
        "classDescription": "class contained all basic information/functinality of all user right access error of the core"
    }
