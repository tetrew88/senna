"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostSourceName
    target = SennaHostTarget()
    mothers = (FailedUpdateHostSourceName, SennaHostMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "sennaHostMetadataError",
        "event": "failed update senna host source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host source name error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host source name error"
    }
