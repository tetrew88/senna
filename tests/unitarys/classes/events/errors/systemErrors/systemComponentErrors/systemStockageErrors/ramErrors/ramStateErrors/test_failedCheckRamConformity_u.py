"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramStateErrors.failedCheckRamConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckRamConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRamConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckRamConformity
    target = RamTarget()
    mothers = (FailedCheckSystemStockageConformity, RamStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "ramStateError",
        "event": "failed check ram conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check ram conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check ram conformity error"
    }
