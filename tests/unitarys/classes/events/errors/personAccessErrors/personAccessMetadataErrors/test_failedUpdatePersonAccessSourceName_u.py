"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessSourceName
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "personAccessMetadataError",
        "event": "failed update person access source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access source name error",
        "classDescription": "class contained all basic information/functinality of a failed update person access source name error"
    }
