"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userOperationErrors.failedChangeUserPerson import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserPerson_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserPerson

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserPerson
    target = UserTarget()
    mothers = (UserOperationError,)
    defaultValues = {
        "changedUserPersonName": "",
        "changedUserPersonState": "",
        "userAction": "changePerson",
        "eventType": "userOperationError",
        "event": "failed change user person",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user person error",
        "classDescription": "class contained all basic information/functinality of a failed change user person error"
    }
