"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesFileCloned
    target = BytesFileTarget()
