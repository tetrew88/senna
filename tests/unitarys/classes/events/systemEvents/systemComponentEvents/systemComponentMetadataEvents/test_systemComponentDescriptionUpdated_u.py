"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentDescriptionUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "systemComponentMetadataEvent",
        "event": "system component description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component description updated event",
        "classDescription": "class contained all basic information/functinality of a system component description updated event"
    }
