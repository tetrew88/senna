"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileStatusChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileStatusChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileStatusChanged
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "changeStatus",
        "domicileAttributeName": "domicileStatus",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile status changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile status changed event",
        "classDescription": "class contained all basic information/functinality of a domicile status changed event"
    }