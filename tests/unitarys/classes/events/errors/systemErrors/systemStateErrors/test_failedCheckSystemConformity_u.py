"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedCheckSystemConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSystemConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSystemConformity
    target = SystemTarget()
    mothers = (SystemStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemStateError",
        "event": "failed check system conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check system conformity error"
    }
