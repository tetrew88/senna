"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileInitialized
    target = BytesFileTarget()
