"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationExtraData
    target = ApplicationTarget()
    mothers = (ApplicationMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "applicationMetadataError",
        "event": "failed update application extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update application extra data error"
    }
