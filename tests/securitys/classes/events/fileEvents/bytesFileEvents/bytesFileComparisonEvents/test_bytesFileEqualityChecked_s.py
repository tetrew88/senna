"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileEqualityChecked
    target = BytesFileTarget()
