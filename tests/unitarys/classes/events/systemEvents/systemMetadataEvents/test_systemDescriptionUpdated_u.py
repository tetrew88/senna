"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemDescriptionUpdated
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "systemMetadataEvent",
        "event": "system description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system description updated event",
        "classDescription": "class contained all basic information/functinality of a system description updated event"
    }
