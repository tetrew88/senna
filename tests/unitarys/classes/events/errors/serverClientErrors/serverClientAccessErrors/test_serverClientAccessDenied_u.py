"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.serverClientAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientAccessDenied
    target = ServerClientTarget()
    mothers = (ServerClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "serverClientAccessError",
        "event": "server client access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of server client access denied error",
        "classDescription": "class contained all basic information/functinality of a server client access denied error"
    }
