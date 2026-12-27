"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.sennaHostMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostMetadataError
    target = SennaHostTarget()
    mothers = (HostMetadataError, SennaHostError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "sennaHostMetadataError",
        "event": "senna host metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host metadata error",
        "classDescription": "class contained all basic information/functinality of all senna host metadata error of the core"
    }
