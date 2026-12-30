"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.domicileExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileExpiredError
    target = DomicileTarget()
    mothers = (DomicileLifeCycleError,)
    defaultValues = {
        "eventType": "domicileLifeCycleError",
        "event": "domicile expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of domicile expired error",
        "classDescription": "class contained all basic information/functinality of a domicile expired error"
    }