"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerIdentity
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "elementManagerMetadataError",
        "event": "failed update element manager identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager identity error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager identity error"
    }