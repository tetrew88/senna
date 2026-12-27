"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.bytesLogFileEvents.bytesLogFileStorageEvents.bytesLogFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesLogFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesLogFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesLogFileUnregistered
    target = BytesLogFileTarget()
