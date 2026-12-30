"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedResetDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetDomicileMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()
    mothers = (FailedResetMonitorTimeToLive, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed reset domicile monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset domicile monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset domicile monitor time to live error"
    }