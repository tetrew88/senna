"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedInspectUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectUserRight
    target = UserRightTarget()
    mothers = (UserRightAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "userRightAccessError",
        "event": "failed inspect user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect user right error",
        "classDescription": "class contained all basic information/functinality of a failed inspect user right error"
    }
