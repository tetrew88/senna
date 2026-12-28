"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedCheckModConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckModConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckModConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckModConformity
    target = ModTarget()
    mothers = (ModStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "modStateError",
        "event": "failed check mod conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check mod conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check mod conformity error"
    }
