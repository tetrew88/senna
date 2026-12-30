"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateDomicileExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateDomicileExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateDomicileExtraData
    target = DomicileTarget()
    mothers = (DomicileMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "domicileMetadataError",
        "event": "failed update domicile extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update domicile extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update domicile extra data error"
    }