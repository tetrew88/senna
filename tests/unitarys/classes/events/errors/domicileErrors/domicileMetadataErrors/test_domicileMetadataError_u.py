"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.domicileMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMetadataError
    target = DomicileTarget()
    mothers = (ClassMetadataError, DomicileError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "domicileMetadataError",
        "event": "domicile metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of domicile metadata error",
        "classDescription": "class contained all basic information/functinality of all domicile metadata error of the core"
    }