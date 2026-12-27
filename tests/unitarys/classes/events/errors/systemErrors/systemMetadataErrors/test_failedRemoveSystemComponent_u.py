"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedRemoveSystemComponent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveSystemComponent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveSystemComponent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveSystemComponent
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "systemComponents",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "failed remove system component",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove system component error",
        "classDescription": "class contained all basic information/functinality of a failed remove system component error"
    }
