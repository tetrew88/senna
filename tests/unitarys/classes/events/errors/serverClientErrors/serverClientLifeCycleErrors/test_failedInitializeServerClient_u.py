"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedInitializeServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeServerClient
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed initialize server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize server client error",
        "classDescription": "class contained all basic information/functinality of a failed initialize server client error"
    }
