"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceIdentity
    target = InterfaceTarget()
    mothers = (InterfaceMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "interfaceMetadataError",
        "event": "failed update interface identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface identity error",
        "classDescription": "class contained all basic information/functinality of a failed update interface identity error"
    }
