"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileLocked
    target = BytesFileTarget()
