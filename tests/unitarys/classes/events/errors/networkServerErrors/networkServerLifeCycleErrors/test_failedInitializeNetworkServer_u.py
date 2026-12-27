"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedInitializeNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed initialize network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize network server error",
        "classDescription": "class contained all basic information/functinality of a failed initialize network server error"
    }
