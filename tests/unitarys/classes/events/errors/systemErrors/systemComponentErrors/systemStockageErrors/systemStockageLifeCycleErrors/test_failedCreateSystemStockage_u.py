"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCreateSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedCreateSystemComponent, FailedCreateFolder, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed create system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed create system stockage error"
    }
