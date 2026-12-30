"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileIdentity
    target = DomicileTarget()
    mothers = (DomicileMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "domicileMetadataError",
        "event": "failed update domicile identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile identity error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile identity error"
    }