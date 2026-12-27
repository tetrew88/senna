"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCreateRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateRam
    target = RamTarget()
    mothers = (FailedCreateSystemStockage, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed create ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create ram error",
        "classDescription": "class contained all basic information/functinality of a failed create ram error"
    }
