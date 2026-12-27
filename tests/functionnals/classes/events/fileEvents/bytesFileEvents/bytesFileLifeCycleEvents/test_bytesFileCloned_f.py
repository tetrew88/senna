"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.bytesFileEvents.bytesFileLifeCycleEvents.bytesFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesFileCloned
    target = BytesFileTarget()
