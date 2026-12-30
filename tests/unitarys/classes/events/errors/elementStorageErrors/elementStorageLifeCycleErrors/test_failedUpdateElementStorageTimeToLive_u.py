"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageLifeCycleErrors.failedUpdateElementStorageTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementStorageTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementStorageTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementStorageTimeToLive
    target = ElementStorageTarget()
    mothers = (ElementStorageLifeCycleError,)
    defaultValues = {
        "eventType": "elementStorageLifeCycleError",
        "event": "failed update element storage time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element storage time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update element storage time to live error"
    }