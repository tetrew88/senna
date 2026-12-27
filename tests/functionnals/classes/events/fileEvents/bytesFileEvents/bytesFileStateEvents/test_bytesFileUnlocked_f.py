"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileUnlocked
    target = BytesFileTarget()
