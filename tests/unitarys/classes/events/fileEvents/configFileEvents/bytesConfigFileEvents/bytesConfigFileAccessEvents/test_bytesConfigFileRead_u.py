"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileRead import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesConfigFileRead_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileRead

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesConfigFileRead
    target = BytesConfigFileTarget()
    mothers = (BytesFileRead, ConfigFileRead, BytesConfigFileAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "bytesConfigFileAccessEvent",
        "event": "bytes config file read",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file read event",
        "classDescription": "class contained all basic information/functinality of a bytes config file read event"
    }
