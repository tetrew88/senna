"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostMetadataEvents.externalHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostSourceNameUpdated
    target = ExternalHostTarget()
    mothers = (HostSourceNameUpdated, ExternalHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "externalHostMetadataEvent",
        "event": "external host source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host source name updated event",
        "classDescription": "class contained all basic information/functinality of an external host source name updated event"
    }
