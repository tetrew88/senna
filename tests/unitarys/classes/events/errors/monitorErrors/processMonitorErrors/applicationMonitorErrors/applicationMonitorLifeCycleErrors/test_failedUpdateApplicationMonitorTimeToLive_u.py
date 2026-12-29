"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorLifeCycleErrors.failedUpdateApplicationMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationMonitorTimeToLive
    target = ApplicationMonitorTarget()
    mothers = (FailedUpdateProcessMonitorTimeToLive, ApplicationMonitorLifeCycleError)
    defaultValues = {
        "eventType": "applicationMonitorLifeCycleError",
        "event": "failed update application monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update application monitor time to live error"
    }
