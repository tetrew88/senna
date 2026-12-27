"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCreateHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateHost
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed create host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create host error",
        "classDescription": "class contained all basic information/functinality of a failed create host error"
    }
