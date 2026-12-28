"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedCheckApplicationConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckApplicationConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckApplicationConformity
    target = ApplicationTarget()
    mothers = (ApplicationStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "applicationStateError",
        "event": "failed check application conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check application conformity error"
    }
