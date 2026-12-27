"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedInitializeSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSennaHost
    target = SennaHostTarget()
    mothers = (FailedInitializeHost, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed initialize senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize senna host error",
        "classDescription": "class contained all basic information/functinality of a failed initialize senna host error"
    }
