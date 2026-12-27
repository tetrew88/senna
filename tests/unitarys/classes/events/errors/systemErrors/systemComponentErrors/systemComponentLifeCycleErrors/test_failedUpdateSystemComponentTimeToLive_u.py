"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentLifeCycleErrors.failedUpdateSystemComponentTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSystemComponentTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSystemComponentTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSystemComponentTimeToLive
    target = SystemComponentTarget()
    mothers = (SystemComponentLifeCycleError,)
    defaultValues = {
        "eventType": "systemComponentLifeCycleError",
        "event": "failed update system component time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update system component time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update system component time to live error"
    }
