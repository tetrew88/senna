"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileFloorsCount import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileFloorsCount_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileFloorsCount

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileFloorsCount
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "changeFloorsCount",
        "domicileAttributeName": "domicileFloorsCount",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed change domicile floors count",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile floors count error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile floors count error"
    }