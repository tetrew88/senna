"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_userAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserAccessDenied
    target = UserTarget()
    mothers = (UserAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userAccessError",
        "event": "user access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of user access denied error",
        "classDescription": "class contained all basic information/functinality of a user access denied error"
    }
