"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeExtraDataUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "graphicThemeMetadataEvent",
        "event": "graphic theme extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme extra data updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme extra data updated event"
    }
