"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageSourceNameUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "elementStorageMetadataEvent",
        "event": "element storage source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage source name updated event",
        "classDescription": "class contained all basic information/functinality of an element storage source name updated event"
    }