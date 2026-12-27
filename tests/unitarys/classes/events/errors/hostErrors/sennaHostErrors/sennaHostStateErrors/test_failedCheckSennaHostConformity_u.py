"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedCheckSennaHostConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckSennaHostConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSennaHostConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckSennaHostConformity
    target = SennaHostTarget()
    mothers = (FailedCheckHostConformity, SennaHostStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateError",
        "event": "failed check senna host conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check senna host conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check senna host conformity error"
    }
