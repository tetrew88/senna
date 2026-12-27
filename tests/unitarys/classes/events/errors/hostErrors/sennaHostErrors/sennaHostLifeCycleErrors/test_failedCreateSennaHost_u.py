"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCreateSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSennaHost
    target = SennaHostTarget()
    mothers = (FailedCreateHost, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed create senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create senna host error",
        "classDescription": "class contained all basic information/functinality of a failed create senna host error"
    }
