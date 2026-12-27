"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_bytesConfigFileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the BytesConfigFileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = BytesConfigFileDiffChecked
    target = BytesConfigFileTarget()
    mothers = (BytesFileDiffChecked, ConfigFileDiffChecked, BytesConfigFileComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesConfigFileComparisonEvent",
        "event": "bytes config file diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes config file diff checked event",
        "classDescription": "class contained all basic information/functinality of a bytes config file diff checked event"
    }
