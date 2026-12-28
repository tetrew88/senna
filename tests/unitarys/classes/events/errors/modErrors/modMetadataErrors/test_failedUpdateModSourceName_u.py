"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateModSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateModSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateModSourceName
    target = ModTarget()
    mothers = (ModMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "modMetadataError",
        "event": "failed update mod source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update mod source name error",
        "classDescription": "class contained all basic information/functinality of a failed update mod source name error"
    }
