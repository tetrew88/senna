"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedResetServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetServerClientTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetServerClientTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetServerClientTimeToLive
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "failed reset server client time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset server client time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset server client time to live error"
    }
