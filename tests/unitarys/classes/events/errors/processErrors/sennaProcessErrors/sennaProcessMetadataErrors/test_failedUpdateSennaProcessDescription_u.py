"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessDescription
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessDescription, SennaProcessMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "sennaProcessMetadataError",
        "event": "failed update senna process description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process description error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process description error"
    }
