"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.serverClientExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientExpiredError
    target = ServerClientTarget()
    mothers = (ServerClientLifeCycleError,)
    defaultValues = {
        "eventType": "serverClientLifeCycleError",
        "event": "server client expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of server client expired error",
        "classDescription": "class contained all basic information/functinality of a server client expired error"
    }
