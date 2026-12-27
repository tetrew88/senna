"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCloneServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneServerClient
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed clone server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone server client error",
        "classDescription": "class contained all basic information/functinality of a failed clone server client error"
    }
