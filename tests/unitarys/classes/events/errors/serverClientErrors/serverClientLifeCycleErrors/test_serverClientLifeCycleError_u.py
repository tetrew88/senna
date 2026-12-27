"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientLifeCycleError
    target = ServerClientTarget()
    mothers = (ClassLifeCycleError, ServerClientError)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "server client life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client life cycle error",
        "classDescription": "class contained all basic information/functinality of all server client life cycle error of the core"
    }
