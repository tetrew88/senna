"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStateErrors.failedCheckProcessConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProcessConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProcessConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProcessConformity
    target = ProcessTarget()
    mothers = (ProcessStateError,)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "processStateError",
        "event": "failed check process conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check process conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check process conformity error"
    }
