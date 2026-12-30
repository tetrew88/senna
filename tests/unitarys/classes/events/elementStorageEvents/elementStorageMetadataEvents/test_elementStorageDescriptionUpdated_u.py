"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageDescriptionUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "elementStorageMetadataEvent",
        "event": "element storage description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage description updated event",
        "classDescription": "class contained all basic information/functinality of an element storage description updated event"
    }