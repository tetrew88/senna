"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personInformationChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_personInformationChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PersonInformationChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PersonInformationChanged
    target = PersonTarget()
    mothers = (PersonOperationEvent,)
    defaultValues = {
        "changedPersonInformation": "",
        "changedPersonInformationState": "",
        "personAction": "changeInformation",
        "eventType": "personOperationEvent",
        "event": "person information changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of person information changed event",
        "classDescription": "class contained all basic information/functinality of a person information changed event"
    }
