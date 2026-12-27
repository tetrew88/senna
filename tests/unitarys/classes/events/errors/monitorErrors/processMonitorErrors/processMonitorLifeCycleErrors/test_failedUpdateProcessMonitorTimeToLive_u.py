"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedUpdateProcessMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitorTimeToLive
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed update process monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor time to live error"
    }
