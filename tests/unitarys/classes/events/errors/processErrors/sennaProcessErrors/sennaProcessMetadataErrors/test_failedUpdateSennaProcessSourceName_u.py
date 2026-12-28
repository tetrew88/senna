"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateSennaProcessSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateSennaProcessSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateSennaProcessSourceName
    target = SennaProcessTarget()
    mothers = (FailedUpdateProcessSourceName, SennaProcessMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "sennaProcessMetadataError",
        "event": "failed update senna process source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update senna process source name error",
        "classDescription": "class contained all basic information/functinality of a failed update senna process source name error"
    }
