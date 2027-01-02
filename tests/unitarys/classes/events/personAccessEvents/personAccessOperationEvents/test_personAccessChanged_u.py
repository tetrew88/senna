"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personAccessChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonAccessChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonAccessChanged
    target = PersonAccessTarget()
    mothers = (PersonAccessOperationEvent,)
    defaultValues = {
        "changedPersonAccessInformation": "",
        "changedPersonAccessState": "",
        "personAccessAction": "changeAccess",
        "eventType": "personAccessOperationEvent",
        "event": "person access changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person access changed event",
        "classDescription": "class contained all basic information/functinality of a person access changed event"
    }
