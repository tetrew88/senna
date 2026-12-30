"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageIdentityUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "elementStorageMetadataEvent",
        "event": "element storage identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage identity updated event",
        "classDescription": "class contained all basic information/functinality of an element storage identity updated event"
    }