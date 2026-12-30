"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.failedUpdateHomeAutomationManagerTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerTimeToLive
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerLifeCycleError,)
    defaultValues = {
        "eventType": "homeAutomationManagerLifeCycleError",
        "event": "failed update home automation manager time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager time to live error"
    }