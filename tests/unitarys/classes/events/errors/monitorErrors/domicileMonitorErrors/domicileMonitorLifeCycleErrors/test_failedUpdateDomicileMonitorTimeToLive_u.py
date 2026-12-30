"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileMonitorTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()
    mothers = (FailedUpdateMonitorTimeToLive, DomicileMonitorLifeCycleError)
    defaultValues = {
        "eventType": "domicileMonitorLifeCycleError",
        "event": "failed update domicile monitor time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile monitor time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile monitor time to live error"
    }