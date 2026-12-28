"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModExtraData
    target = ModTarget()
    mothers = (ModMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "modMetadataError",
        "event": "failed update mod extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update mod extra data error"
    }
