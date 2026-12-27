"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileAnalyzed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileAnalyzed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileAnalyzed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileAnalyzed
    target = BytesFileTarget()
