"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStateEvents.bytesLogFileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileActivated
    target = BytesLogFileTarget()
