"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessLifeCycleErrors.sennaProcessExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessExpiredError
    target = SennaProcessTarget()
    mothers = (ProcessExpiredError, SennaProcessLifeCycleError)
    defaultValues = {
        "eventType": "sennaProcessLifeCycleError",
        "event": "senna process expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of senna process expired error",
        "classDescription": "class contained all basic information/functinality of a senna process expired error"
    }
