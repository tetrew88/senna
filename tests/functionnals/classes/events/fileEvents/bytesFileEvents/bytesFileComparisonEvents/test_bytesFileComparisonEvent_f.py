"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileComparisonEvents.bytesFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileComparisonEvent
    target = BytesFileTarget()
