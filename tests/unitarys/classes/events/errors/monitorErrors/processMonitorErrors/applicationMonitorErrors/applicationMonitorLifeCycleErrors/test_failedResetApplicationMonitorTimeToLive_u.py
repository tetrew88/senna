"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedResetApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetApplicationMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
    mothers = (FailedResetProcessMonitorTimeToLive, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed reset application monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset application monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset application monitor time to live error"
    }
