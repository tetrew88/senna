"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientTimeToLive
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed update server client time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update server client time to live error"
    }
