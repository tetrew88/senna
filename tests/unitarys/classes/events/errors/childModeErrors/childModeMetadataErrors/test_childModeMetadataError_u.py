"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeMetadataErrors.childModeMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeMetadataError
    target = ChildModeTarget()
    mothers = (ClassMetadataError, ChildModeError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "childModeMetadataError",
        "event": "child mode metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode metadata error",
        "classDescription": "class contained all basic information/functinality of all child mode metadata error of the core"
    }
