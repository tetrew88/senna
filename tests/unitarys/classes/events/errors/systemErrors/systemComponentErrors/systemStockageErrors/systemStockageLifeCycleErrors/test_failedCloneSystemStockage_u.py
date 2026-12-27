"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedCloneSystemStockage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneSystemStockage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneSystemStockage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneSystemStockage
    target = SystemStockageTarget()
    mothers = (FailedCloneSystemComponent, FailedCloneFolder, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed clone system stockage",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone system stockage error",
        "classDescription": "class contained all basic information/functinality of a failed clone system stockage error"
    }
