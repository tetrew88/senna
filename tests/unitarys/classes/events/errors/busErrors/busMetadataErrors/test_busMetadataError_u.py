"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busMetadataErrors.busMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_busMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusMetadataError
    target = BusTarget()
    mothers = (ClassMetadataError, BusError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "busMetadataError",
        "event": "bus metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bus metadata error",
        "classDescription": "class contained all basic information/functinality of all bus metadata error of the core"
    }
