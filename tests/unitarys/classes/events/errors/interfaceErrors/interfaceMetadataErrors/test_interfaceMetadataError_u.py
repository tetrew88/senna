"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.interfaceMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceMetadataError
    target = InterfaceTarget()
    mothers = (ClassMetadataError, InterfaceError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "interfaceMetadataError",
        "event": "interface metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of interface metadata error",
        "classDescription": "class contained all basic information/functinality of all interface metadata error of the core"
    }
