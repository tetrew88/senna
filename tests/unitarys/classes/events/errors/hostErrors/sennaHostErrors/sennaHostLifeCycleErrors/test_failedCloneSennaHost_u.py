"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.failedCloneSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSennaHost
    target = SennaHostTarget()
    mothers = (FailedCloneHost, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "failed clone senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone senna host error",
        "classDescription": "class contained all basic information/functinality of a failed clone senna host error"
    }
