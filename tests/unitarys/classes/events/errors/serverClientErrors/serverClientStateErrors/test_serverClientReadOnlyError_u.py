"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStateErrors.serverClientReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientReadOnlyError
    target = ServerClientTarget()
    mothers = (ServerClientStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "serverClientStateError",
        "event": "server client read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of server client read only error",
        "classDescription": "class contained all basic information/functinality of a server client read only error"
    }
