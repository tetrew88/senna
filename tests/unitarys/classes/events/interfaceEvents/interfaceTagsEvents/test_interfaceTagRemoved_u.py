"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTagRemoved
    target = InterfaceTarget()
    mothers = (InterfaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "interfaceTagsEvent",
        "event": "interface tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface tag removed event",
        "classDescription": "class contained all basic information/functinality of an interface tag removed event"
    }
