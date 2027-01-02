"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.invalidGraphicThemeChecksum import *
from tests.commons.commonOperationTests_u import *

class Test_invalidGraphicThemeChecksum_u(CommonInvalidChecksumTests_u, unittest.TestCase):
    """
        testing class of the InvalidGraphicThemeChecksum

            heritage:
                CommonInvalidChecksumTests_u
    """

    eventClass = InvalidGraphicThemeChecksum
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessError,)
    defaultValues = {
        "expectedChecksum": "",
        "actualChecksum": "",
        "accessorName": "",
        "accessType": "verify",
        "eventType": "graphicThemeAccessError",
        "event": "invalid graphic theme checksum",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of invalid graphic theme checksum error",
        "classDescription": "class contained all basic information/functinality of an invalid graphic theme checksum error"
    }
