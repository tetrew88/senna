"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTagsEvent
    target = InterfaceTarget()
    mothers = (ClassTagsEvent, InterfaceEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "interfaceTagsEvent",
        "event": "interface tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface tags event",
        "classDescription": "class contained all basic information/functinality of an interface tags event"
    }
