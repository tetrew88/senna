"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostLifeCycleErrors.sennaHostLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostLifeCycleError
    target = SennaHostTarget()
    mothers = (HostLifeCycleError, SennaHostError)
    defaultValues = {
        "eventType": "sennaHostLifeCycleError",
        "event": "senna host life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host life cycle error",
        "classDescription": "class contained all basic information/functinality of all senna host life cycle error of the core"
    }
