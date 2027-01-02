"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceIdentityUpdated
    target = InterfaceTarget()
    mothers = (InterfaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "interfaceMetadataEvent",
        "event": "interface identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface identity updated event",
        "classDescription": "class contained all basic information/functinality of an interface identity updated event"
    }
