"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerDescription
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "elementManagerMetadataError",
        "event": "failed update element manager description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager description error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager description error"
    }