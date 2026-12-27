"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClient
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed update server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client error",
        "classDescription": "class contained all basic information/functinality of a failed update server client error"
    }
