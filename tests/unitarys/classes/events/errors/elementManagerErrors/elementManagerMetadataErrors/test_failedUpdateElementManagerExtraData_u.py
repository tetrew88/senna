"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateElementManagerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateElementManagerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateElementManagerExtraData
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "elementManagerMetadataError",
        "event": "failed update element manager extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update element manager extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update element manager extra data error"
    }