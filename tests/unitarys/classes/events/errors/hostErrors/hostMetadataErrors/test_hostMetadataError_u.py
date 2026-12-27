"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostMetadataErrors.hostMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostMetadataError
    target = HostTarget()
    mothers = (ClassMetadataError, HostError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "hostMetadataError",
        "event": "host metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host metadata error",
        "classDescription": "class contained all basic information/functinality of all host metadata error of the core"
    }
