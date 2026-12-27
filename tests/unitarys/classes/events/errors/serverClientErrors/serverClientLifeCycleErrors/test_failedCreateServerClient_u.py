"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedCreateServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateServerClient
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed create server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create server client error",
        "classDescription": "class contained all basic information/functinality of a failed create server client error"
    }
