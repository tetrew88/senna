"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceDescription
    target = InterfaceTarget()
    mothers = (InterfaceMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "interfaceMetadataError",
        "event": "failed update interface description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface description error",
        "classDescription": "class contained all basic information/functinality of a failed update interface description error"
    }
