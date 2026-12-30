"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileOperationError
    target = DomicileTarget()
    mothers = (DomicileOperationEvent, DomicileError)
    defaultValues = {
        "domicileAction": "",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "domicile operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile operation error",
        "classDescription": "class contained all basic information/functinality of all domicile operation error of the core"
    }