"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.elementManagerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerMetadataError
    target = ElementManagerTarget()
    mothers = (ClassMetadataError, ElementManagerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "elementManagerMetadataError",
        "event": "element manager metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of element manager metadata error",
        "classDescription": "class contained all basic information/functinality of all element manager metadata error of the core"
    }