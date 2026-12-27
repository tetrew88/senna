"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileExpired
    target = BytesLogFileTarget()
