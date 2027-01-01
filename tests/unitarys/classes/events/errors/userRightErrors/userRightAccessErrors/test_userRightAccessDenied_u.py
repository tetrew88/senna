"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.userRightAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightAccessDenied
    target = UserRightTarget()
    mothers = (UserRightAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userRightAccessError",
        "event": "user right access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of user right access denied error",
        "classDescription": "class contained all basic information/functinality of a user right access denied error"
    }
