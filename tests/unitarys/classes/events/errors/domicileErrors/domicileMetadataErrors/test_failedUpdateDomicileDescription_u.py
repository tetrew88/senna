"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileDescription
    target = DomicileTarget()
    mothers = (DomicileMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "domicileMetadataError",
        "event": "failed update domicile description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile description error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile description error"
    }