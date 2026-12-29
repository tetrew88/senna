"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userStateErrors.failedCheckUserConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserConformity
    target = UserTarget()
    mothers = (UserStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userStateError",
        "event": "failed check user conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check user conformity error"
    }
