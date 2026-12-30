"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedResetElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetElementStorageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetElementStorageTimeToLive
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed reset element storage time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset element storage time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset element storage time to live error"
    }