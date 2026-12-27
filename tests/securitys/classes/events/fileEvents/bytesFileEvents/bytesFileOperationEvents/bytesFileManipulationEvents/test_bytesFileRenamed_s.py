"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileRenamed
    target = BytesFileTarget()
