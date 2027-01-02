"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeSourceNameUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "graphicThemeMetadataEvent",
        "event": "graphic theme source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme source name updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme source name updated event"
    }
