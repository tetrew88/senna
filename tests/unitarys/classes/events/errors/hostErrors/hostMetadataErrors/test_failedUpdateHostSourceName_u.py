"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostSourceName
    target = HostTarget()
    mothers = (HostMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "hostMetadataError",
        "event": "failed update host source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host source name error",
        "classDescription": "class contained all basic information/functinality of a failed update host source name error"
    }
