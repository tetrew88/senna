"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedAddSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddSystemComponent
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "systemComponents",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "failed add system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add system component error",
        "classDescription": "class contained all basic information/functinality of a failed add system component error"
    }
