"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedInitializeHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeHost
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed initialize host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize host error",
        "classDescription": "class contained all basic information/functinality of a failed initialize host error"
    }
