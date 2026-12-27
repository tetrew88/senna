"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileEqualityChecked
    target = BytesFileTarget()
