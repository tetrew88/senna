"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.modMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMetadataError
    target = ModTarget()
    mothers = (ClassMetadataError, ModError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "modMetadataError",
        "event": "mod metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of mod metadata error",
        "classDescription": "class contained all basic information/functinality of all mod metadata error of the core"
    }
