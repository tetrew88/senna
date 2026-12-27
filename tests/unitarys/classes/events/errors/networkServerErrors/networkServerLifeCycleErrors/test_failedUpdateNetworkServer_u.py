"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedUpdateNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed update network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update network server error",
        "classDescription": "class contained all basic information/functinality of a failed update network server error"
    }
