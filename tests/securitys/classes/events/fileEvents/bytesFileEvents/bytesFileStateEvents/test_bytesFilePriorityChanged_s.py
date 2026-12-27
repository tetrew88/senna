"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFilePriorityChanged
    target = BytesFileTarget()
