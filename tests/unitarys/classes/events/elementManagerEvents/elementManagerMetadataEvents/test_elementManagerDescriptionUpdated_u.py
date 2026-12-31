"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerDescriptionUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "elementManagerMetadataEvent",
        "event": "element manager description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager description updated event",
        "classDescription": "class contained all basic information/functinality of an element manager description updated event"
    }