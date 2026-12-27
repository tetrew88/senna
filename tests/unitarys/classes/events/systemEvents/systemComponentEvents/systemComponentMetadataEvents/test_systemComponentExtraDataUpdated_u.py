"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentExtraDataUpdated
    target = SystemComponentTarget()
    mothers = (SystemComponentMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "systemComponentMetadataEvent",
        "event": "system component extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component extra data updated event",
        "classDescription": "class contained all basic information/functinality of a system component extra data updated event"
    }
