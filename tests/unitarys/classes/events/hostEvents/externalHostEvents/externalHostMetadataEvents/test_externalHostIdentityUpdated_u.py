"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostIdentityUpdated
    target = ExternalHostTarget()
    mothers = (HostIdentityUpdated, ExternalHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "externalHostMetadataEvent",
        "event": "external host identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host identity updated event",
        "classDescription": "class contained all basic information/functinality of an external host identity updated event"
    }
