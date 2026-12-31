"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerSourceName
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "elementManagerMetadataError",
        "event": "failed update element manager source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager source name error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager source name error"
    }