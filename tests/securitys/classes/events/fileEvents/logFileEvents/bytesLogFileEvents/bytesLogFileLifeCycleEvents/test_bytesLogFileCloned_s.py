"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileLifeCycleEvents.bytesLogFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileCloned
    target = BytesLogFileTarget()
