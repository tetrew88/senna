"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientExtraData
    target = ServerClientTarget()
    mothers = (ServerClientMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "serverClientMetadataError",
        "event": "failed update server client extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update server client extra data error"
    }
