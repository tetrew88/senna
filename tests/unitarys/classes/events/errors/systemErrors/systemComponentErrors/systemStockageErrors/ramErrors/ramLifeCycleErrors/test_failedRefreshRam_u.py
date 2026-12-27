"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedRefreshRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshRam
    target = RamTarget()
    mothers = (FailedRefreshSystemStockage, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed refresh ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh ram error",
        "classDescription": "class contained all basic information/functinality of a failed refresh ram error"
    }
