"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonIdentity
    target = PersonTarget()
    mothers = (PersonMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "personMetadataError",
        "event": "failed update person identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person identity error",
        "classDescription": "class contained all basic information/functinality of a failed update person identity error"
    }
