"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesFileConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesFileConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesFileConformityChecked
    target = BytesFileTarget()
    mothers = (FileConformityChecked, BytesFileStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateEvent",
        "event": "bytes file conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file conformity checked event",
        "classDescription": "class contained all basic information/functinality of a bytes file conformity checked event"
    }
