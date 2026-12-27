"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedUpdateRamTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRamTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRamTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRamTimeToLive
    target = RamTarget()
    mothers = (FailedUpdateSystemStockageTimeToLive, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed update ram time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update ram time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update ram time to live error"
    }
