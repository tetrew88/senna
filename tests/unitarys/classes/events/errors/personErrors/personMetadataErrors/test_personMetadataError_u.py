"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.personMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_personMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonMetadataError
    target = PersonTarget()
    mothers = (ClassMetadataError, PersonError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "personMetadataError",
        "event": "person metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of person metadata error",
        "classDescription": "class contained all basic information/functinality of all person metadata error of the core"
    }
