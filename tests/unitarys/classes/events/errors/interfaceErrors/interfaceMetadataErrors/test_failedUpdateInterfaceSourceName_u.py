"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.interfaceErrors.interfaceMetadataErrors.failedUpdateInterfaceSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateInterfaceSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateInterfaceSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateInterfaceSourceName
    target = InterfaceTarget()
    mothers = (InterfaceMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "interfaceMetadataError",
        "event": "failed update interface source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update interface source name error",
        "classDescription": "class contained all basic information/functinality of a failed update interface source name error"
    }
