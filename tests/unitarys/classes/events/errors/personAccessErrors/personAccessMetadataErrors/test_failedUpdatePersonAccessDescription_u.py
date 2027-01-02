"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessDescription
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "personAccessMetadataError",
        "event": "failed update person access description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access description error",
        "classDescription": "class contained all basic information/functinality of a failed update person access description error"
    }
