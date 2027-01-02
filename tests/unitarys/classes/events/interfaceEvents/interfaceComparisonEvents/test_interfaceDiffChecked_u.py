"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceComparisonEvents.interfaceDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_interfaceDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the InterfaceDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = InterfaceDiffChecked
    target = InterfaceTarget()
    mothers = (InterfaceComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "interfaceComparisonEvent",
        "event": "interface diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of interface diff checked event",
        "classDescription": "class contained all basic information/functinality of an interface diff checked event"
    }
