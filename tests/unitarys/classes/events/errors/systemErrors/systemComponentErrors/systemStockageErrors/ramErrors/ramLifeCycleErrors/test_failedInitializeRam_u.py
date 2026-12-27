"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedInitializeRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeRam
    target = RamTarget()
    mothers = (FailedInitializeSystemStockage, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed initialize ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize ram error",
        "classDescription": "class contained all basic information/functinality of a failed initialize ram error"
    }
