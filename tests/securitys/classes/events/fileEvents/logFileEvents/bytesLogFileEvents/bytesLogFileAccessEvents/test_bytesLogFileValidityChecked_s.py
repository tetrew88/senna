"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileAccessEvents.bytesLogFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileValidityChecked
    target = BytesLogFileTarget()
