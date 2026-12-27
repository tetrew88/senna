"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedLockSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSennaHost
    target = SennaHostTarget()
    mothers = (FailedLockHost, SennaHostStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateError",
        "event": "failed lock senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock senna host error",
        "classDescription": "class contained all basic information/functinality of a failed lock senna host error"
    }
