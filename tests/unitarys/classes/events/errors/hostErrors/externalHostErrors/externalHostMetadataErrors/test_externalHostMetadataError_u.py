"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostMetadataErrors.externalHostMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostMetadataError
    target = ExternalHostTarget()
    mothers = (HostMetadataError, ExternalHostError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "externalHostMetadataError",
        "event": "external host metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host metadata error",
        "classDescription": "class contained all basic information/functinality of all external host metadata error of the core"
    }
