"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateApplicationSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateApplicationSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateApplicationSourceName
    target = ApplicationTarget()
    mothers = (ApplicationMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "applicationMetadataError",
        "event": "failed update application source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update application source name error",
        "classDescription": "class contained all basic information/functinality of a failed update application source name error"
    }
