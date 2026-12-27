"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedRefreshSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRefreshSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRefreshSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRefreshSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedRefreshSystemComponent, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed refresh system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed refresh system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed refresh system stockage error"
    }
