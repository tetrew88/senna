"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMetadataError
    target = SystemTarget()
    mothers = (ClassMetadataError, SystemError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "system metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of system metadata error",
        "classDescription": "class contained all basic information/functinality of all system metadata error of the core"
    }
