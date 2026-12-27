"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedUpdateHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHost
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed update host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host error",
        "classDescription": "class contained all basic information/functinality of a failed update host error"
    }
