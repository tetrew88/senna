"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientIdentity
    target = ServerClientTarget()
    mothers = (ServerClientMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "serverClientMetadataError",
        "event": "failed update server client identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client identity error",
        "classDescription": "class contained all basic information/functinality of a failed update server client identity error"
    }
