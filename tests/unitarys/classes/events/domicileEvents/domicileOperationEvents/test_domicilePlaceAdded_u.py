"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicilePlaceAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePlaceAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePlaceAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePlaceAdded
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "addPlace",
        "domicileAttributeName": "domicilePlaces",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile place added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile place added event",
        "classDescription": "class contained all basic information/functinality of a domicile place added event"
    }