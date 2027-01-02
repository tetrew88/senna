"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceTagsEvents.interfaceTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_interfaceTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InterfaceTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InterfaceTagAdded
    target = InterfaceTarget()
    mothers = (InterfaceTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "interfaceTagsEvent",
        "event": "interface tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface tag added event",
        "classDescription": "class contained all basic information/functinality of an interface tag added event"
    }
