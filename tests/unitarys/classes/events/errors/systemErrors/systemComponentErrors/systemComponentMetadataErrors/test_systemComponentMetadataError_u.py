"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.systemComponentMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentMetadataError
    target = SystemComponentTarget()
    mothers = (ClassMetadataError, SystemComponentError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemComponentMetadataError",
        "event": "system component metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system component metadata error",
        "classDescription": "class contained all basic information/functinality of all system component metadata error of the core"
    }
