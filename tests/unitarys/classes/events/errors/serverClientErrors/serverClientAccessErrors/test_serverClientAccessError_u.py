"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientAccessError
    target = ServerClientTarget()
    mothers = (ClassAccessError, ServerClientError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "serverClientAccessError",
        "event": "server client access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of server client access error",
        "classDescription": "class contained all basic information/functinality of all server client access error of the core"
    }
