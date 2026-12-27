"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileDisabled
    target = BytesLogFileTarget()
