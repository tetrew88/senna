"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_graphicThemeChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = GraphicThemeChecksumVerified
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessEvent,)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "graphicThemeAccessEvent",
        "event": "graphic theme checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme checksum verified event",
        "classDescription": "class contained all basic information/functinality of a graphic theme checksum verified event"
    }
