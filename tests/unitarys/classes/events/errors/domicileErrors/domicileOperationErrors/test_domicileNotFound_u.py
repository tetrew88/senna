"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.domicileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileNotFound
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "search",
        "domicileAttributeName": "",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "domicile not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of domicile not found error",
        "classDescription": "class contained all basic information/functinality of a domicile not found error"
    }