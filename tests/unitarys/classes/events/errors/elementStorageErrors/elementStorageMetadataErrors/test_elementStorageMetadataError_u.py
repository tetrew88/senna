"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementStorageErrors.elementStorageMetadataErrors.elementStorageMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageMetadataError
    target = ElementStorageTarget()
    mothers = (ClassMetadataError, ElementStorageError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "elementStorageMetadataError",
        "event": "element storage metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element storage metadata error",
        "classDescription": "class contained all basic information/functinality of all element storage metadata error of the core"
    }