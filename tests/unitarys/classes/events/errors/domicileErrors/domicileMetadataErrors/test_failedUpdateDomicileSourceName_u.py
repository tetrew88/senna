"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileSourceName
    target = DomicileTarget()
    mothers = (DomicileMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "domicileMetadataError",
        "event": "failed update domicile source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile source name error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile source name error"
    }