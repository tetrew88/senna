"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileInitialized
    target = BytesFileTarget()
