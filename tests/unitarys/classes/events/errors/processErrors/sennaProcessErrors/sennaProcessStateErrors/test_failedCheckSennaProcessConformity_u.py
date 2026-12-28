"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStateErrors.failedCheckSennaProcessConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSennaProcessConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaProcessConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSennaProcessConformity
    target = SennaProcessTarget()
    mothers = (FailedCheckProcessConformity, SennaProcessStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaProcessStateError",
        "event": "failed check senna process conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna process conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check senna process conformity error"
    }
