"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentNotFound
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "systemComponents",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "system component not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of system component not found error",
        "classDescription": "class contained all basic information/functinality of a system component not found error"
    }
