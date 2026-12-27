"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostExpiredError
    target = SennaHostTarget()
    mothers = (HostExpiredError, SennaHostLifeCycleError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "senna host expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of senna host expired error",
        "classDescription": "class contained all basic information/functinality of a senna host expired error"
    }
