"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.userAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserAccessError
    target = UserTarget()
    mothers = (ClassAccessError, UserError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "userAccessError",
        "event": "user access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of user access error",
        "classDescription": "class contained all basic information/functinality of all user access error of the core"
    }
