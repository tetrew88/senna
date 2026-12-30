"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_homeAutomationManagerRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HomeAutomationManagerRegistered
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "homeAutomationManagerStorageEvent",
        "event": "home automation manager registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager registered event",
        "classDescription": "class contained all basic information/functinality of a home automation manager registered event"
    }