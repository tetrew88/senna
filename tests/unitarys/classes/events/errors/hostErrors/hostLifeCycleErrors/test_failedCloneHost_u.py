"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.failedCloneHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneHost
    target = HostTarget()
    mothers = (HostLifeCycleError,)
    defaultValues = {
        "eventType": "hostLifeCycleError",
        "event": "failed clone host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone host error",
        "classDescription": "class contained all basic information/functinality of a failed clone host error"
    }
