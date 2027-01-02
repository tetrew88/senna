"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.graphicThemeErrors.graphicThemeAccessErrors.failedCheckGraphicThemeChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckGraphicThemeChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckGraphicThemeChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckGraphicThemeChecksum
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "graphicThemeAccessError",
        "event": "failed check graphic theme checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check graphic theme checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check graphic theme checksum error"
    }
