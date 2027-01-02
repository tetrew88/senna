"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.personAccessMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessMetadataError
    target = PersonAccessTarget()
    mothers = (ClassMetadataError, PersonAccessError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personAccessMetadataError",
        "event": "person access metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person access metadata error",
        "classDescription": "class contained all basic information/functinality of all person access metadata error of the core"
    }
