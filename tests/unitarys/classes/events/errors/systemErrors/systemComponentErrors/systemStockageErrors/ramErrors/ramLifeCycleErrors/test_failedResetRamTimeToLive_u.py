"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedResetRamTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetRamTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetRamTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetRamTimeToLive
    target = RamTarget()
    mothers = (FailedResetSystemStockageTimeToLive, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed reset ram time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset ram time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset ram time to live error"
    }
