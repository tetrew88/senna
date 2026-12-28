"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessIdentityUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessIdentityUpdated, ExternalProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "externalProcessMetadataEvent",
        "event": "external process identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process identity updated event",
        "classDescription": "class contained all basic information/functinality of an external process identity updated event"
    }
