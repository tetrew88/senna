"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerIdentityUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "elementManagerMetadataEvent",
        "event": "element manager identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager identity updated event",
        "classDescription": "class contained all basic information/functinality of an element manager identity updated event"
    }