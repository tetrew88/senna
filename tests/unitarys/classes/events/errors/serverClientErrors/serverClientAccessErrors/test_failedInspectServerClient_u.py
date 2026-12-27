"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientAccessErrors.failedInspectServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectServerClient
    target = ServerClientTarget()
    mothers = (ServerClientAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "serverClientAccessError",
        "event": "failed inspect server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect server client error",
        "classDescription": "class contained all basic information/functinality of a failed inspect server client error"
    }
