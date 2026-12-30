"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileOperationEvents.domicileFilesChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileFilesChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileFilesChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileFilesChanged
    target = DomicileTarget()
    mothers = (DomicileOperationEvent,)
    defaultValues = {
        "domicileAction": "changeFiles",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationEvent",
        "event": "domicile files changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile files changed event",
        "classDescription": "class contained all basic information/functinality of a domicile files changed event"
    }