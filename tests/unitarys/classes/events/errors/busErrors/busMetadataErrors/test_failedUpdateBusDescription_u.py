"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusDescription
    target = BusTarget()
    mothers = (BusMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "busMetadataError",
        "event": "failed update bus description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus description error",
        "classDescription": "class contained all basic information/functinality of a failed update bus description error"
    }
