"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceExtraData
    target = InterfaceTarget()
    mothers = (InterfaceMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "interfaceMetadataError",
        "event": "failed update interface extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update interface extra data error"
    }
