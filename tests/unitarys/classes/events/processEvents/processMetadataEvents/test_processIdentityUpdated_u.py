"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessIdentityUpdated
    target = ProcessTarget()
    mothers = (ProcessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "processMetadataEvent",
        "event": "process identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process identity updated event",
        "classDescription": "class contained all basic information/functinality of a process identity updated event"
    }
