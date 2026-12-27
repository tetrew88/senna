"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedInitializeSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedInitializeSystemComponent, FailedInitializeFolder, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed initialize system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed initialize system stockage error"
    }
