"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicilePlaceNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicilePlaceNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicilePlaceNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicilePlaceNotFound
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "searchPlace",
        "domicileAttributeName": "domicilePlaces",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "domicile place not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of domicile place not found error",
        "classDescription": "class contained all basic information/functinality of a domicile place not found error"
    }