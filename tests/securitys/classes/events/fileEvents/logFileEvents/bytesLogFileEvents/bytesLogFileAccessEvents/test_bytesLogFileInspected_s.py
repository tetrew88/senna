"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileInspected
    target = BytesLogFileTarget()
