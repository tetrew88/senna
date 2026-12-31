"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerSourceNameUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "elementManagerMetadataEvent",
        "event": "element manager source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager source name updated event",
        "classDescription": "class contained all basic information/functinality of an element manager source name updated event"
    }