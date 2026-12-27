"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileStateEvents.bytesFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileModificationDenied
    target = BytesFileTarget()
