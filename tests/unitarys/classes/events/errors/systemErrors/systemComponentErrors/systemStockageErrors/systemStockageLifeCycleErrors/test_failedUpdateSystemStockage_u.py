"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponent, FailedUpdateFolder, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed update system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage error"
    }
