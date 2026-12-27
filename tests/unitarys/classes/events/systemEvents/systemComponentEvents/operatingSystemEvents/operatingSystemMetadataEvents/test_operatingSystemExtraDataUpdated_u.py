"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemExtraDataUpdated
    target = OperatingSystemTarget()
    mothers = (SystemComponentExtraDataUpdated, OperatingSystemMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "operatingSystemMetadataEvent",
        "event": "operating system extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system extra data updated event",
        "classDescription": "class contained all basic information/functinality of an operating system extra data updated event"
    }
