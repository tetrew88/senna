"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileWriteEvents.bytesConfigFileWritten import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileWritten_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileWritten

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileWritten
    target = BytesConfigFileTarget()
