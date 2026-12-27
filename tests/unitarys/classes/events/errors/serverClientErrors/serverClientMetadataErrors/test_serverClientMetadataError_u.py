"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.serverClientMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientMetadataError
    target = ServerClientTarget()
    mothers = (ClassMetadataError, ServerClientError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "serverClientMetadataError",
        "event": "server client metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client metadata error",
        "classDescription": "class contained all basic information/functinality of all server client metadata error of the core"
    }
