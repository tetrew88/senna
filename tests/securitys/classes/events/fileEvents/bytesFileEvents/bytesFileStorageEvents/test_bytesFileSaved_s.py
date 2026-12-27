"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStorageEvents.bytesFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileSaved
    target = BytesFileTarget()
