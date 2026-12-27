"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.systemComponentAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentAlreadyExists
    target = SystemTarget()
    mothers = (SystemMetadataError,)
    defaultValues = {
        "metadataField": "systemComponents",
        "modifiedKeys": [],
        "eventType": "systemMetadataError",
        "event": "system component already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system component already exists error",
        "classDescription": "class contained all basic information/functinality of a system component already exists error"
    }
