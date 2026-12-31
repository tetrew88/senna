"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerMetadataEvents.elementManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerExtraDataUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "elementManagerMetadataEvent",
        "event": "element manager extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager extra data updated event",
        "classDescription": "class contained all basic information/functinality of an element manager extra data updated event"
    }