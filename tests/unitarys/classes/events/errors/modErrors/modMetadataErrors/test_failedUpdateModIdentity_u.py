"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModIdentity
    target = ModTarget()
    mothers = (ModMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "modMetadataError",
        "event": "failed update mod identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod identity error",
        "classDescription": "class contained all basic information/functinality of a failed update mod identity error"
    }
