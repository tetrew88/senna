"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedChangeDomicileStatus import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeDomicileStatus_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeDomicileStatus

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeDomicileStatus
    target = DomicileTarget()
    mothers = (DomicileOperationError,)
    defaultValues = {
        "domicileAction": "changeStatus",
        "domicileAttributeName": "domicileStatus",
        "domicileOldValue": "",
        "domicileNewValue": "",
        "domicilePlaceId": "",
        "domicilePlaceName": "",
        "domicilePlaceType": "",
        "eventType": "domicileOperationError",
        "event": "failed change domicile status",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change domicile status error",
        "classDescription": "class contained all basic information/functinality of a failed change domicile status error"
    }