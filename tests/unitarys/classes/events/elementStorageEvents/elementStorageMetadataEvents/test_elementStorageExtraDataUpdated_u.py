"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageMetadataEvents.elementStorageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementStorageExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementStorageExtraDataUpdated
    target = ElementStorageTarget()
    mothers = (ElementStorageMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "elementStorageMetadataEvent",
        "event": "element storage extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage extra data updated event",
        "classDescription": "class contained all basic information/functinality of an element storage extra data updated event"
    }