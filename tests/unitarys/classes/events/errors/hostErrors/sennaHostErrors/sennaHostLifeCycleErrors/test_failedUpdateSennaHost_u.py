"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedUpdateSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHost
    target = SennaHostTarget()
    mothers = (FailedUpdateHost, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed update senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host error"
    }
