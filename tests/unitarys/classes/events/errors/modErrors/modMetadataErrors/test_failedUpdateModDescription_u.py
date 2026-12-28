"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModDescription
    target = ModTarget()
    mothers = (ModMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "modMetadataError",
        "event": "failed update mod description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod description error",
        "classDescription": "class contained all basic information/functinality of a failed update mod description error"
    }
