"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceDescriptionUpdated
    target = InterfaceTarget()
    mothers = (InterfaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "interfaceMetadataEvent",
        "event": "interface description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface description updated event",
        "classDescription": "class contained all basic information/functinality of an interface description updated event"
    }
