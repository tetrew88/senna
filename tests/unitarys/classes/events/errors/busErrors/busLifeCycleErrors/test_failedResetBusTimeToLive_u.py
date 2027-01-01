"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedResetBusTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetBusTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetBusTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetBusTimeToLive
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed reset bus time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset bus time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset bus time to live error"
    }
