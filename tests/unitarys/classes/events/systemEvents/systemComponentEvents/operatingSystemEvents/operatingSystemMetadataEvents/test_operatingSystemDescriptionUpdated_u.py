"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemDescriptionUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentDescriptionUpdated, OperatingSystemMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "operatingSystemMetadataEvent",
        "event": "operating system description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system description updated event",
        "classDescription": "class contained all basic information/functinality of an operating system description updated event"
    }
