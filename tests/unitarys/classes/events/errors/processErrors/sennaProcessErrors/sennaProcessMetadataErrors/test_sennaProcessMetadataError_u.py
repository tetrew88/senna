"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.sennaProcessMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessMetadataError
    target = SennaProcessTarget()
    mothers = (ProcessMetadataError, SennaProcessError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "sennaProcessMetadataError",
        "event": "senna process metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process metadata error",
        "classDescription": "class contained all basic information/functinality of all senna process metadata error of the core"
    }
