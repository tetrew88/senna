"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientDescription
    target = ServerClientTarget()
    mothers = (ServerClientMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "serverClientMetadataError",
        "event": "failed update server client description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client description error",
        "classDescription": "class contained all basic information/functinality of a failed update server client description error"
    }
