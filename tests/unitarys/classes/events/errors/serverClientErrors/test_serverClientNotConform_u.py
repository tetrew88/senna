"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientNotConform
    target = ServerClientTarget()
    mothers = (ClassNotConform, ServerClientError)
    defaultValues = {
        "eventType": "serverClientError",
        "event": "server client not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of server client not conform error",
        "classDescription": "class contained all basic information/functinality of a server client not conform error"
    }
