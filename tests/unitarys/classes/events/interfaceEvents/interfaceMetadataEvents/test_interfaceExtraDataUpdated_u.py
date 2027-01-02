"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceMetadataEvents.interfaceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceExtraDataUpdated
    target = InterfaceTarget()
    mothers = (InterfaceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "interfaceMetadataEvent",
        "event": "interface extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface extra data updated event",
        "classDescription": "class contained all basic information/functinality of an interface extra data updated event"
    }
