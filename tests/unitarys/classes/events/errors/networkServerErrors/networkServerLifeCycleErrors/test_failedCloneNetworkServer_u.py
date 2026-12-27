"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCloneNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed clone network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone network server error",
        "classDescription": "class contained all basic information/functinality of a failed clone network server error"
    }
