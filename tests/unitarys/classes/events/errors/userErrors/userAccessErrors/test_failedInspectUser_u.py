"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userAccessErrors.failedInspectUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectUser
    target = UserTarget()
    mothers = (UserAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userAccessError",
        "event": "failed inspect user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect user error",
        "classDescription": "class contained all basic information/functinality of a failed inspect user error"
    }
