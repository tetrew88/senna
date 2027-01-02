"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeIdentityUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "graphicThemeMetadataEvent",
        "event": "graphic theme identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme identity updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme identity updated event"
    }
