"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileComparisonEvent
    target = BytesFileTarget()
