"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.failedUpdateHostDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHostDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHostDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHostDescription
    target = HostTarget()
    mothers = (HostMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "hostMetadataError",
        "event": "failed update host description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update host description error",
        "classDescription": "class contained all basic information/functinality of a failed update host description error"
    }
