"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileAccessEvents.bytesFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileInspected
    target = BytesFileTarget()
