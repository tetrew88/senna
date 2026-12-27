"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileStateChanged
    target = BytesLogFileTarget()
