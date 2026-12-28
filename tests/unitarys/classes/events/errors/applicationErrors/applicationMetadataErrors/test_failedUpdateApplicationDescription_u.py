"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationDescription
    target = ApplicationTarget()
    mothers = (ApplicationMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "applicationMetadataError",
        "event": "failed update application description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application description error",
        "classDescription": "class contained all basic information/functinality of a failed update application description error"
    }
