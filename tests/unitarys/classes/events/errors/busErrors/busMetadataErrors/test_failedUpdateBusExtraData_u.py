"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusExtraData
    target = BusTarget()
    mothers = (BusMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "busMetadataError",
        "event": "failed update bus extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update bus extra data error"
    }
