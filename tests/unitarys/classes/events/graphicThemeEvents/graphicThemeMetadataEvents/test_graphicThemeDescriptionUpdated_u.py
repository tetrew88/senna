"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeDescriptionUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "graphicThemeMetadataEvent",
        "event": "graphic theme description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme description updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme description updated event"
    }
