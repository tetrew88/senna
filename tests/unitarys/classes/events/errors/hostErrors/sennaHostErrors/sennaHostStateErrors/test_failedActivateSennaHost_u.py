"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStateErrors.failedActivateSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateSennaHost
    target = SennaHostTarget()
    mothers = (FailedActivateHost, SennaHostStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "sennaHostStateError",
        "event": "failed activate senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate senna host error",
        "classDescription": "class contained all basic information/functinality of a failed activate senna host error"
    }
