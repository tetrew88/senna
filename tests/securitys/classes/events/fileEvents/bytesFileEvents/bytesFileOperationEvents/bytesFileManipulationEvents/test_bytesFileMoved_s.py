"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileMoved
    target = BytesFileTarget()
