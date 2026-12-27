"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileCloned import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = BytesConfigFileCloned
    target = BytesConfigFileTarget()
    mothers = (BytesFileCloned, ConfigFileCloned, BytesConfigFileLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "bytesConfigFileLifeCycleEvent",
        "event": "bytes config file cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file cloned event",
        "classDescription": "class contained all basic information/functinality of a bytes config file cloned event"
    }
