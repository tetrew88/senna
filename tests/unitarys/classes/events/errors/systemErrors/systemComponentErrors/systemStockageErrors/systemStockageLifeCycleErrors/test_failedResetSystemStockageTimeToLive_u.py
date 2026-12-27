"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedResetSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetSystemStockageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetSystemStockageTimeToLive
    target = SystemStockageTarget()
    mothers = (FailedResetSystemComponentTimeToLive, FailedResetFolderTimeToLive, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed reset system stockage time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset system stockage time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset system stockage time to live error"
    }
