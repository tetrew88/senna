"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostMetadataErrors.failedUpdateSennaHostDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaHostDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaHostDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaHostDescription
    target = SennaHostTarget()
    mothers = (FailedUpdateHostDescription, SennaHostMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "sennaHostMetadataError",
        "event": "failed update senna host description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna host description error",
        "classDescription": "class contained all basic information/functinality of a failed update senna host description error"
    }
