"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.failedUpdateBusSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBusSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBusSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBusSourceName
    target = BusTarget()
    mothers = (BusMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "busMetadataError",
        "event": "failed update bus source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bus source name error",
        "classDescription": "class contained all basic information/functinality of a failed update bus source name error"
    }
