"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileRegistered
    target = BytesLogFileTarget()
