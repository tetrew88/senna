"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessIdentity
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "personAccessMetadataError",
        "event": "failed update person access identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access identity error",
        "classDescription": "class contained all basic information/functinality of a failed update person access identity error"
    }
