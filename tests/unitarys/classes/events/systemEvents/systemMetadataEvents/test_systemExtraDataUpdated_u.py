"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemExtraDataUpdated
    target = SystemTarget()
    mothers = (SystemMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "systemMetadataEvent",
        "event": "system extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system extra data updated event",
        "classDescription": "class contained all basic information/functinality of a system extra data updated event"
    }
