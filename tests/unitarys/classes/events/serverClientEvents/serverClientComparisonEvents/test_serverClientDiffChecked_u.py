"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientComparisonEvents.serverClientDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_serverClientDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ServerClientDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ServerClientDiffChecked
    target = ServerClientTarget()
    mothers = (ServerClientComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "serverClientComparisonEvent",
        "event": "server client diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of server client diff checked event",
        "classDescription": "class contained all basic information/functinality of a server client diff checked event"
    }
