"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerLifeCycleErrors.failedCreateNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerLifeCycleError,)
    defaultValues = {
        "eventType": "networkServerLifeCycleError",
        "event": "failed create network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create network server error",
        "classDescription": "class contained all basic information/functinality of a failed create network server error"
    }
