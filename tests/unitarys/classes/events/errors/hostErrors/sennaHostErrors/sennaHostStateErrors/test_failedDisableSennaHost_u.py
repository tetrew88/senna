"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedDisableSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableSennaHost
    target = SennaHostTarget()
    mothers = (FailedDisableHost, SennaHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "sennaHostStateError",
        "event": "failed disable senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable senna host error",
        "classDescription": "class contained all basic information/functinality of a failed disable senna host error"
    }
