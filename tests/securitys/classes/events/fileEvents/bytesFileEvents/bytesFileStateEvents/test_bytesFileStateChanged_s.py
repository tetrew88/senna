"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileStateChanged
    target = BytesFileTarget()
