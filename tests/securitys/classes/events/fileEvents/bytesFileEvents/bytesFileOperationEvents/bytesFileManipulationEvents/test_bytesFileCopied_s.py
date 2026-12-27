"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileOperationEvents.bytesFileManipulationEvents.bytesFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileCopied
    target = BytesFileTarget()
