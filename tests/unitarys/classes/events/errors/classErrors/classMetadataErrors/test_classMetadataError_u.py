"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classMetadataErrors.classMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_classMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ClassMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ClassMetadataError
    target = MainClassTarget()
    mothers = (ClassMetadataEvent, ClassError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "classMetadataError",
        "event": "class metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of class metadata error",
        "classDescription": "class contained all basic information/functinality of all class metadata error of the core"
    }
