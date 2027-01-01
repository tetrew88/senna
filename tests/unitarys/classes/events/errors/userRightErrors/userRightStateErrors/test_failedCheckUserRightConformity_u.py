"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedCheckUserRightConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckUserRightConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserRightConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckUserRightConformity
    target = UserRightTarget()
    mothers = (UserRightStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "userRightStateError",
        "event": "failed check user right conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user right conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check user right conformity error"
    }
