"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonDescription
    target = PersonTarget()
    mothers = (PersonMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "personMetadataError",
        "event": "failed update person description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person description error",
        "classDescription": "class contained all basic information/functinality of a failed update person description error"
    }
