"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedUnlockSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSennaHost
    target = SennaHostTarget()
    mothers = (FailedUnlockHost, SennaHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateError",
        "event": "failed unlock senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock senna host error",
        "classDescription": "class contained all basic information/functinality of a failed unlock senna host error"
    }
