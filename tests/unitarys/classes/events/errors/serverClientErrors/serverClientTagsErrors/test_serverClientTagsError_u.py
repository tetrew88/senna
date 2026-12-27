"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.serverClientTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientTagsError
    target = ServerClientTarget()
    mothers = (ClassTagsError, ServerClientError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "serverClientTagsError",
        "event": "server client tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client tags error",
        "classDescription": "class contained all basic information/functinality of all server client tags error of the core"
    }
