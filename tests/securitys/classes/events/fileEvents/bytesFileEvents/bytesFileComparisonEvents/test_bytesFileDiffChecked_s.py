"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileDiffChecked
    target = BytesFileTarget()
