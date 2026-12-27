"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileOperationEvent
    target = BytesConfigFileTarget()
