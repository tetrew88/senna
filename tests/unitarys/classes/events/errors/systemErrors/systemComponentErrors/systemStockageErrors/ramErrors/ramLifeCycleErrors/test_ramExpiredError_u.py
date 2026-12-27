"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.ramExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamExpiredError
    target = RamTarget()
    mothers = (SystemStockageExpiredError, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "ram expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of ram expired error",
        "classDescription": "class contained all basic information/functinality of a ram expired error"
    }
