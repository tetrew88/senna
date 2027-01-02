"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonSourceName
    target = PersonTarget()
    mothers = (PersonMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "personMetadataError",
        "event": "failed update person source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person source name error",
        "classDescription": "class contained all basic information/functinality of a failed update person source name error"
    }
