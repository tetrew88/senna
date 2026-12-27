"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileWriteEvent
    target = BytesConfigFileTarget()
