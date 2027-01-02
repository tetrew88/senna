"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessMetadataErrors.failedUpdatePersonAccessExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonAccessExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonAccessExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonAccessExtraData
    target = PersonAccessTarget()
    mothers = (PersonAccessMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "personAccessMetadataError",
        "event": "failed update person access extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person access extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update person access extra data error"
    }
