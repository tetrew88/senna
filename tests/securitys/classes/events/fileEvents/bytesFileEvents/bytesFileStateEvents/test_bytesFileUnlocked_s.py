"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileUnlocked
    target = BytesFileTarget()
