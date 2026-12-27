"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramLifeCycleErrors.failedCloneRam import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneRam_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneRam

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneRam
    target = RamTarget()
    mothers = (FailedCloneSystemStockage, RamLifeCycleError)
    defaultValues = {
        "eventType": "ramLifeCycleError",
        "event": "failed clone ram",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone ram error",
        "classDescription": "class contained all basic information/functinality of a failed clone ram error"
    }
