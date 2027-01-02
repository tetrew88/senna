"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonExtraData
    target = PersonTarget()
    mothers = (PersonMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "personMetadataError",
        "event": "failed update person extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update person extra data error"
    }
