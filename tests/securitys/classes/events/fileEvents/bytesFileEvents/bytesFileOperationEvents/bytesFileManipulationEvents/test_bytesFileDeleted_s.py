"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileDeleted
    target = BytesFileTarget()
