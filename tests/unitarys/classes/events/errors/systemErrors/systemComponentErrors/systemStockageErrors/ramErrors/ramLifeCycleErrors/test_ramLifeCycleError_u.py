"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamLifeCycleError
    target = RamTarget()
    mothers = (SystemStockageLifeCycleError, RamError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "ram life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of ram life cycle error",
        "classDescription": "class contained all basic information/functinality of a ram life cycle error"
    }
