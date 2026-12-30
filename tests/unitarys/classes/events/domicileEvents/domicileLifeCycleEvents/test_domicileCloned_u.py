"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_domicileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the DomicileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = DomicileCloned
    target = DomicileTarget()
    mothers = (DomicileLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile cloned event",
        "classDescription": "class contained all basic information/functinality of a domicile cloned event"
    }