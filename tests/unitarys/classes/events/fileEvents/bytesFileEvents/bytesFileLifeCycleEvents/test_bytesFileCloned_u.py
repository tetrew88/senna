"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_bytesFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the BytesFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = BytesFileCloned
    target = BytesFileTarget()
    mothers = (FileCloned, BytesFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "bytesFileLifeCycleEvent",
        "event": "bytes file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes file cloned event",
        "classDescription": "class contained all basic information/functinality of a bytes file cloned event"
    }
