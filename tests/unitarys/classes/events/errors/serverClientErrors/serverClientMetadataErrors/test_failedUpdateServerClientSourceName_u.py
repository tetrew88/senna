"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientSourceName
    target = ServerClientTarget()
    mothers = (ServerClientMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "serverClientMetadataError",
        "event": "failed update server client source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client source name error",
        "classDescription": "class contained all basic information/functinality of a failed update server client source name error"
    }
