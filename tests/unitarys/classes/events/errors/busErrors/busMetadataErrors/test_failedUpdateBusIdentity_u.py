"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusIdentity
    target = BusTarget()
    mothers = (BusMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "busMetadataError",
        "event": "failed update bus identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus identity error",
        "classDescription": "class contained all basic information/functinality of a failed update bus identity error"
    }
