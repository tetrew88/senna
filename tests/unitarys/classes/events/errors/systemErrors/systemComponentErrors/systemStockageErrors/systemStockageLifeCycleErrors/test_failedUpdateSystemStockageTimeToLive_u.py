"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemStockageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemStockageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemStockageTimeToLive
    target = SystemStockageTarget()
    mothers = (FailedUpdateSystemComponentTimeToLive, FailedUpdateFolderTimeToLive, SystemStockageLifeCycleError)
    defaultValues = {
        "eventType": "systemStockageLifeCycleError",
        "event": "failed update system stockage time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system stockage time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update system stockage time to live error"
    }
