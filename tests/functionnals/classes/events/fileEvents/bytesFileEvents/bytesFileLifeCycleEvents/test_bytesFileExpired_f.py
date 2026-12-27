"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileExpired
    target = BytesFileTarget()
