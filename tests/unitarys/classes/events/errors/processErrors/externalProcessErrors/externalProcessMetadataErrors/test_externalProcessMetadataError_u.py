"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessMetadataErrors.externalProcessMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessMetadataError
    target = ExternalProcessTarget()
    mothers = (ProcessMetadataError, ExternalProcessError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "externalProcessMetadataError",
        "event": "external process metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process metadata error",
        "classDescription": "class contained all basic information/functinality of all external process metadata error of the core"
    }
