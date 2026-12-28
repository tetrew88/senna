"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.sennaProcessLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessLifeCycleError
    target = SennaProcessTarget()
    mothers = (ProcessLifeCycleError, SennaProcessError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "senna process life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process life cycle error",
        "classDescription": "class contained all basic information/functinality of all senna process life cycle error of the core"
    }
