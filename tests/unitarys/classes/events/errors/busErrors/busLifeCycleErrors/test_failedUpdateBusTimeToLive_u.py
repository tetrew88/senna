"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBusTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusTimeToLive
    target = BusTarget()
    mothers = (BusLifeCycleError,)
    defaultValues = {
        "eventType": "busLifeCycleError",
        "event": "failed update bus time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update bus time to live error"
    }
