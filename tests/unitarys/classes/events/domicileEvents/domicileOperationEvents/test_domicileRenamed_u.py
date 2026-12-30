"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileRenamed import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileRenamed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileRenamed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileRenamed
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "rename",
        "domicileAttributeName": "domicileName",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile renamed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile renamed event",
        "classDescription": "class contained all basic information/functinality of a domicile renamed event"
    }