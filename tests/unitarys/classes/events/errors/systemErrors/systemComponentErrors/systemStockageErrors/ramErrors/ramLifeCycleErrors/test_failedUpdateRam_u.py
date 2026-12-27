"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRam
    target = RamTarget()
    mothers = (FailedUpdateSystemStockage, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed update ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram error",
        "classDescription": "class contained all basic information/functinality of a failed update ram error"
    }
